# IaC-terraform-network-cfg  
Below is an infra automation framework, based on [Network as Code IOS-XE](https://netascode.cisco.com/docs/start/iosxe/introduction/) documentation.  
### Agent/runners  
One option is to run a specific container per task, which would require an official container registry. Another option is to build a custom Docker/Podman image with all the tools we need.    

![alt text](drawings/gitlab_pipeline_v08.png)  
*NaC: generic design*  

## GitLab runner   
### Download and start a Podman container (GitLab runner)  
Below command activates Podman's API socket for your current non-root user and sets it to start automatically when you log in  
```
systemctl --user enable --now podman.socket
```  

Start the container  
```
podman run -d \
  --name gitlab-runner \
  --restart always \
  --security-opt label=disable \
  -v $XDG_RUNTIME_DIR/podman/podman.sock:/var/run/docker.sock \
  -v gitlab-runner-config:/etc/gitlab-runner \
  docker.io/gitlab/gitlab-runner:latest
```  
### GitLab runner registration  
[Registering runners](https://docs.gitlab.com/runner/register/)  
Use a self-signed certificate from GitLab instance  
```
podman exec ace230f99924 sh -c 'mkdir -p /etc/gitlab-runner/certs && openssl s_client -showcerts -connect gitlab.homelab.com:443 </dev/null 2>/dev/null | openssl x509 -outform PEM > /etc/gitlab-runner/certs/gitlab.homelab.com.crt'
```  
Register the runner  
```
podman exec -it ace230f99924 gitlab-runner register \
  --non-interactive \
  --url "https://gitlab.homelab.com/" \
  --token glrt-74qKOAQQYFlbqNbxfe9zp286MQp0OjEKdToxCw.01.121abm2zx \
  --executor "docker" \
  --docker-image alpine:latest \
  --docker-pull-policy "if-not-present" \
  --description "podman-runner1"
```  

## Terraform / OpenTofu  

```
!
netconf-yang
!
username admin privilege 15 secret <MY_PASSWORD>
!
interface GigabitEthernet1
 ip address 192.168.12.21 255.255.255.0
 negotiation auto
!
! line vty 0 4
!  login local
! transport input ssh
!
```


> [!NOTE]
> Fix DNS issue  
> Find a Path to **config.toml** file for **gitlab-runner** container  
> ```podman inspect -f '{{ range .Mounts }}{{ if eq .Destination "/etc/gitlab-runner" }}{{ .Source }}{{ end }}{{ end }}' gitlab-runner```  
> Edit the file  
> ```sudo nano /home/pawel/.local/share/containers/storage/volumes/gitlab-runner-config/_data/config.toml```  
> Add below part
> ```  
>[runners.docker]  
>    extra_hosts = ["gitlab.homelab.com:192.168.12.105"]  
>```  

## Jenkins  
Grant Jenkins access to GitLab projects:  
[Create a group access token](https://docs.gitlab.com/user/group/settings/group_access_tokens/#create-a-group-access-token/)  

GitLab <-> Jenkins, webhook integration
[Configure GitLab project](https://docs.gitlab.com/integration/jenkins/)  

### Add Jenkins agent as Podman container   
• Navigate to Nodes. Go to **Manage Jenkins > Nodes** (or Manage Nodes and Clouds) and click **New Node**  
• Name the agent. Enter a descriptive name (such as agent2_podman), select **Permanent Agent**, and click **Create**  
• Set the root directory. Enter /home/jenkins/agent in the Remote root directory field  
• Add labels. Type a label like **podman2** or linux so your Jenkinsfile pipelines can target this specific agent  
• Select the launch method. Choose Launch agent by connecting it to the controller. Checking Use WebSocket is recommended so the agent communicates over your standard HTTP/HTTPS port (8080) without requiring a separate TCP port (50000)  
• Copy the secret. Click Save, **click on your newly created node in the list**, and copy the secret key shown in the example command   

Execute below command on Podman server:  
```
podman run -d --name agent2_podman --restart unless-stopped --init -v jenkins-agent-workdir:/home/jenkins/agent docker.io/jenkins/inbound-agent:latest -url http://jenkins.homelab.com:8080 -webSocket -secret a958e5d3aab0e68e4bfaf81915ed1d8dce20411c8e767c3b9585ec539ca00647 -name "agent2_podman"
```  

> [!NOTE]
> Gitlab: check Webhooks send to Jenkins  
> Jenkins: check Triggers  

> [!NOTE]
> Usefull Podman commands:  
> ```podman ps```      # list the running containers  
> ```podman ps -a```   # This command is used to show all the running and exited containers  
> ```podman stop <container-name>``` # stops a running container  
> ```podman rm <container-name>```   # delete a stopped container  
> ```podman start <container-name / container-id>```  # start the container  

Tools:
- Github (single source of truth)  
- GitLab (on-premise) 
- GitLab runner (Podman container)  
- OpenTofu v1.13.11
- Terraform/OpenTofu providers: iosxe, utils, local 
- [Terraform Network-as-Code Cisco IOS-XE module v.1.0.0](https://github.com/netascode/terraform-iosxe-nac-iosxe)
- ~~Terraform cloud (for Terraform state)~~