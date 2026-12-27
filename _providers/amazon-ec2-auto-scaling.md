---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 2
  name: Amazon EC2 Auto Scaling Agentic Access
  operation_count: 130
  slug: amazon-ec2-auto-scaling-agentic-access
  summary_line: 130 operations · 65 acting · 2 human-in-the-loop
api_count: 12
apis:
- baseURL: https://autoscaling.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Auto Scaling Auto Scaling Group API from Amazon EC2 Auto Scaling — 4 operation(s) for ec2 auto scaling auto scaling group.
  name: Amazon EC2 Auto Scaling Ec2 Auto Scaling Auto Scaling Group API
  phrasing_intents:
  - id: CreateAutoScalingGroup
    intent: Create an Auto Scaling group
    question: How do I create an Auto Scaling group that launches instances from a launch template?
  - id: DeleteAutoScalingGroup
    intent: Delete an Auto Scaling group
    question: How do I delete an Auto Scaling group that still has instances running?
  - id: DescribeAutoScalingGroups
    intent: Describe Auto Scaling groups
    question: What is the current desired capacity of my Auto Scaling groups?
  - id: UpdateAutoScalingGroup
    intent: Update an Auto Scaling group
    question: How do I change the launch template on an existing Auto Scaling group?
  phrasing_ops: 4
  slug: amazon-ec2-auto-scaling-auto-scaling-group-api
- baseURL: https://autoscaling.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Auto Scaling Launch Configuration API from Amazon EC2 Auto Scaling — 3 operation(s) for ec2 auto scaling launch configuration.
  name: Amazon EC2 Auto Scaling Ec2 Auto Scaling Launch Configuration API
  phrasing_intents:
  - id: CreateLaunchConfiguration
    intent: Create a launch configuration
    question: How do I create a launch configuration for an Auto Scaling group?
  - id: DeleteLaunchConfiguration
    intent: Delete a launch configuration
    question: How do I delete a launch configuration that an Auto Scaling group still uses?
  - id: DescribeLaunchConfigurations
    intent: List launch configurations
    question: Which launch configurations exist in my account?
  phrasing_ops: 3
  slug: amazon-ec2-auto-scaling-launch-configuration-api
- baseURL: https://autoscaling.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Auto Scaling Lifecycle Hook API from Amazon EC2 Auto Scaling — 3 operation(s) for ec2 auto scaling lifecycle hook.
  name: Amazon EC2 Auto Scaling Ec2 Auto Scaling Lifecycle Hook API
  phrasing_intents:
  - id: DeleteLifecycleHook
    intent: Delete a lifecycle hook
    question: How do I remove a lifecycle hook from an Auto Scaling group?
  - id: DescribeLifecycleHooks
    intent: List lifecycle hooks on a group
    question: Which lifecycle hooks are configured on my Auto Scaling group?
  - id: PutLifecycleHook
    intent: Create or update a lifecycle hook
    question: How do I pause instances when they launch or terminate for custom setup?
  phrasing_ops: 3
  slug: amazon-ec2-auto-scaling-lifecycle-hook-api
- baseURL: https://autoscaling.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Auto Scaling Load Balancer API from Amazon EC2 Auto Scaling — 3 operation(s) for ec2 auto scaling load balancer.
  name: Amazon EC2 Auto Scaling Ec2 Auto Scaling Load Balancer API
  phrasing_intents:
  - id: AttachLoadBalancers
    intent: Attach Classic Load Balancers to an Auto Scaling group
    question: How do I register my Auto Scaling group's instances with Classic Load Balancers?
  - id: DescribeLoadBalancers
    intent: List Classic Load Balancers for a group
    question: Which Classic Load Balancers are attached to my Auto Scaling group?
  - id: DetachLoadBalancers
    intent: Detach Classic Load Balancers from an Auto Scaling group
    question: How do I stop Auto Scaling from registering instances with certain Classic Load Balancers?
  phrasing_ops: 3
  slug: amazon-ec2-auto-scaling-load-balancer-api
- baseURL: https://autoscaling.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Auto Scaling Load Balancer Target Group API from Amazon EC2 Auto Scaling — 3 operation(s) for ec2 auto scaling load balancer target group.
  name: Amazon EC2 Auto Scaling Ec2 Auto Scaling Load Balancer Target Group API
  phrasing_intents:
  - id: AttachLoadBalancerTargetGroups
    intent: Attach target groups to an Auto Scaling group
    question: How do I attach an Application Load Balancer target group to an Auto Scaling group?
  - id: DescribeLoadBalancerTargetGroups
    intent: Describe target groups attached to an Auto Scaling group
    question: Which target groups are attached to my Auto Scaling group?
  - id: DetachLoadBalancerTargetGroups
    intent: Detach target groups from an Auto Scaling group
    question: How do I detach a target group from an Auto Scaling group?
  phrasing_ops: 3
  slug: amazon-ec2-auto-scaling-load-balancer-target-group-api
- baseURL: https://autoscaling.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Auto Scaling Notification Configuration API from Amazon EC2 Auto Scaling — 3 operation(s) for ec2 auto scaling notification configuration.
  name: Amazon EC2 Auto Scaling Ec2 Auto Scaling Notification Configuration API
  phrasing_intents:
  - id: DeleteNotificationConfiguration
    intent: Remove an SNS topic from an Auto Scaling group
    question: How do I stop an Auto Scaling group from sending notifications to an SNS topic?
  - id: DescribeNotificationConfigurations
    intent: List SNS notification configurations for Auto Scaling groups
    question: Which Auto Scaling groups are sending notifications to a given SNS topic?
  - id: PutNotificationConfiguration
    intent: Configure an Auto Scaling group to send SNS notifications
    question: How do I get an Auto Scaling group to notify an SNS topic when it scales?
  phrasing_ops: 3
  slug: amazon-ec2-auto-scaling-notification-configuration-api
- baseURL: https://autoscaling.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Auto Scaling Operations API from Amazon EC2 Auto Scaling — 39 operation(s) for ec2 auto scaling operations.
  name: Amazon EC2 Auto Scaling Ec2 Auto Scaling Operations API
  phrasing_intents:
  - id: CompleteLifecycleAction
    intent: Complete a lifecycle hook action
    question: How do I tell Auto Scaling to continue or abandon an instance waiting on a lifecycle hook?
  - id: EnterStandby
    intent: Move instances into standby
    question: How do I temporarily remove instances from an Auto Scaling group without terminating them?
  - id: ExitStandby
    intent: Bring instances back from standby
    question: How do I bring instances back into service after they were put into standby?
  - id: LaunchInstances
    intent: Launch instances into a group
    question: How do I launch a specific number of new instances into an Auto Scaling group?
  - id: RecordLifecycleActionHeartbeat
    intent: Record a heartbeat for a lifecycle action
    question: How do I keep a lifecycle hook from timing out while an instance is waiting?
  - id: ResumeProcesses
    intent: Resume suspended Auto Scaling processes
    question: How do I restart processes that were suspended on an Auto Scaling group?
  - id: RollbackInstanceRefresh
    intent: Roll back an in-progress instance refresh
    question: How do I undo an instance refresh that is in progress?
  - id: SuspendProcesses
    intent: Suspend Auto Scaling processes
    question: How do I temporarily stop scaling processes on an Auto Scaling group?
  phrasing_ops: 39
  slug: amazon-ec2-auto-scaling-operations-api
- baseURL: https://autoscaling.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Auto Scaling Policy API from Amazon EC2 Auto Scaling — 3 operation(s) for ec2 auto scaling policy.
  name: Amazon EC2 Auto Scaling Ec2 Auto Scaling Policy API
  phrasing_intents:
  - id: DeletePolicy
    intent: Delete a scaling policy
    question: How do I remove a scaling policy from an Auto Scaling group?
  - id: DescribePolicies
    intent: List scaling policies
    question: What scaling policies exist in my account?
  - id: ExecutePolicy
    intent: Run a scaling policy immediately
    question: Can I test a scaling policy by running it right away?
  phrasing_ops: 3
  slug: amazon-ec2-auto-scaling-policy-api
- baseURL: https://autoscaling.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Auto Scaling Scaling Plan API from Amazon EC2 Auto Scaling — 4 operation(s) for ec2 auto scaling scaling plan.
  name: Amazon EC2 Auto Scaling Ec2 Auto Scaling Scaling Plan API
  phrasing_intents:
  - id: CreateScalingPlan
    intent: Create a scaling plan
    question: How do I create an Auto Scaling scaling plan for my application?
  - id: DeleteScalingPlan
    intent: Delete a scaling plan
    question: How do I delete a scaling plan I no longer use?
  - id: DescribeScalingPlans
    intent: Describe scaling plans
    question: What scaling plans exist for my application?
  - id: UpdateScalingPlan
    intent: Update a scaling plan
    question: How do I change the scaling instructions on an existing plan?
  phrasing_ops: 4
  slug: amazon-ec2-auto-scaling-scaling-plan-api
- baseURL: https://autoscaling.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Auto Scaling Scheduled Action API from Amazon EC2 Auto Scaling — 3 operation(s) for ec2 auto scaling scheduled action.
  name: Amazon EC2 Auto Scaling Ec2 Auto Scaling Scheduled Action API
  phrasing_intents:
  - id: BatchDeleteScheduledAction
    intent: Delete several scheduled actions at once
    question: How do I remove multiple scheduled actions from an Auto Scaling group in one call?
  - id: DeleteScheduledAction
    intent: Delete one scheduled action
    question: Can I delete a single scheduled scaling action by name?
  - id: DescribeScheduledActions
    intent: List scheduled actions
    question: Which scheduled actions are waiting to run on my Auto Scaling group?
  phrasing_ops: 3
  slug: amazon-ec2-auto-scaling-scheduled-action-api
- baseURL: https://autoscaling.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Auto Scaling Traffic Source API from Amazon EC2 Auto Scaling — 3 operation(s) for ec2 auto scaling traffic source.
  name: Amazon EC2 Auto Scaling Ec2 Auto Scaling Traffic Source API
  phrasing_intents:
  - id: AttachTrafficSources
    intent: Attach load balancers to an Auto Scaling group
    question: How do I attach an Application Load Balancer to an Auto Scaling group?
  - id: DescribeTrafficSources
    intent: Describe traffic sources on an Auto Scaling group
    question: Which load balancers are attached to my Auto Scaling group?
  - id: DetachTrafficSources
    intent: Detach load balancers from an Auto Scaling group
    question: How do I detach a load balancer from an Auto Scaling group?
  phrasing_ops: 3
  slug: amazon-ec2-auto-scaling-traffic-source-api
- baseURL: https://autoscaling.amazonaws.com
  baseurl_source: declared
  description: The Ec2 Auto Scaling Warm Pool API from Amazon EC2 Auto Scaling — 3 operation(s) for ec2 auto scaling warm pool.
  name: Amazon EC2 Auto Scaling Ec2 Auto Scaling Warm Pool API
  phrasing_intents:
  - id: DeleteWarmPool
    intent: Delete an Auto Scaling warm pool
    question: How do I remove the warm pool from an Auto Scaling group?
  - id: DescribeWarmPool
    intent: Describe an Auto Scaling warm pool
    question: What instances are in my Auto Scaling warm pool?
  - id: PutWarmPool
    intent: Create or update an Auto Scaling warm pool
    question: How do I pre-warm instances for an Auto Scaling group?
  phrasing_ops: 3
  slug: amazon-ec2-auto-scaling-warm-pool-api
arazzos:
- description: Resolve a launch configuration, then describe the group using it to audit its policies.
  name: Amazon EC2 Auto Scaling Audit Launch Configuration Usage
  slug: amazon-ec2-auto-scaling-audit-launch-configuration-usage-workflow
- description: Put a scaling policy on a group, confirm it, then manually execute it.
  name: Amazon EC2 Auto Scaling Configure and Execute Scaling Policy
  slug: amazon-ec2-auto-scaling-configure-and-execute-scaling-policy-workflow
- description: Force-delete an Auto Scaling group, confirm it is gone, and delete its launch configuration.
  name: Amazon EC2 Auto Scaling Decommission Group and Launch Configuration
  slug: amazon-ec2-auto-scaling-decommission-group-and-launch-configuration-workflow
- description: Find a group's instances, mark them protected from scale-in, and confirm the group state.
  name: Amazon EC2 Auto Scaling Protect Instances From Scale In
  slug: amazon-ec2-auto-scaling-protect-instances-from-scale-in-workflow
- description: Create a launch configuration, build an Auto Scaling group from it, and confirm the group exists.
  name: Amazon EC2 Auto Scaling Provision Auto Scaling Group
  slug: amazon-ec2-auto-scaling-provision-auto-scaling-group-workflow
- description: Add a lifecycle hook to a group, confirm it, and complete a pending lifecycle action.
  name: Amazon EC2 Auto Scaling Register Lifecycle Hook and Complete Action
  slug: amazon-ec2-auto-scaling-register-lifecycle-hook-and-complete-action-workflow
- description: Start an instance refresh on a group and check its progress, branching on status.
  name: Amazon EC2 Auto Scaling Roll Out Instance Refresh
  slug: amazon-ec2-auto-scaling-roll-out-instance-refresh-workflow
- description: Create a scheduled scaling action on a group and confirm it is registered.
  name: Amazon EC2 Auto Scaling Schedule Capacity Change
  slug: amazon-ec2-auto-scaling-schedule-capacity-change-workflow
- description: Manually set a group's desired capacity, verify it took effect, and review the scaling activity.
  name: Amazon EC2 Auto Scaling Set Desired Capacity and Verify
  slug: amazon-ec2-auto-scaling-set-desired-capacity-and-verify-workflow
artifact_total: 1364
collections:
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=AttachInstances API'
  slug: postman-amazon-ec2-auto-scaling-action-attachinstances-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=AttachLoadBalancers API'
  slug: postman-amazon-ec2-auto-scaling-action-attachloadbalancers-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=AttachLoadBalancerTargetGroups API'
  slug: postman-amazon-ec2-auto-scaling-action-attachloadbalancertargetgroups-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=AttachTrafficSources API'
  slug: postman-amazon-ec2-auto-scaling-action-attachtrafficsources-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=BatchDeleteScheduledAction API'
  slug: postman-amazon-ec2-auto-scaling-action-batchdeletescheduledaction-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=BatchPutScheduledUpdateGroupAction API'
  slug: postman-amazon-ec2-auto-scaling-action-batchputscheduledupdategroupaction-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=CancelInstanceRefresh API'
  slug: postman-amazon-ec2-auto-scaling-action-cancelinstancerefresh-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=CompleteLifecycleAction API'
  slug: postman-amazon-ec2-auto-scaling-action-completelifecycleaction-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=CreateAutoScalingGroup API'
  slug: postman-amazon-ec2-auto-scaling-action-createautoscalinggroup-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=CreateLaunchConfiguration API'
  slug: postman-amazon-ec2-auto-scaling-action-createlaunchconfiguration-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=CreateOrUpdateTags API'
  slug: postman-amazon-ec2-auto-scaling-action-createorupdatetags-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteAutoScalingGroup API'
  slug: postman-amazon-ec2-auto-scaling-action-deleteautoscalinggroup-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteLaunchConfiguration API'
  slug: postman-amazon-ec2-auto-scaling-action-deletelaunchconfiguration-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteLifecycleHook API'
  slug: postman-amazon-ec2-auto-scaling-action-deletelifecyclehook-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteNotificationConfiguration API'
  slug: postman-amazon-ec2-auto-scaling-action-deletenotificationconfiguration-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeletePolicy API'
  slug: postman-amazon-ec2-auto-scaling-action-deletepolicy-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteScheduledAction API'
  slug: postman-amazon-ec2-auto-scaling-action-deletescheduledaction-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteTags API'
  slug: postman-amazon-ec2-auto-scaling-action-deletetags-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteWarmPool API'
  slug: postman-amazon-ec2-auto-scaling-action-deletewarmpool-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeAccountLimits API'
  slug: postman-amazon-ec2-auto-scaling-action-describeaccountlimits-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeAdjustmentTypes API'
  slug: postman-amazon-ec2-auto-scaling-action-describeadjustmenttypes-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeAutoScalingGroups API'
  slug: postman-amazon-ec2-auto-scaling-action-describeautoscalinggroups-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeAutoScalingInstances API'
  slug: postman-amazon-ec2-auto-scaling-action-describeautoscalinginstances-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeAutoScalingNotificationTypes API'
  slug: postman-amazon-ec2-auto-scaling-action-describeautoscalingnotificationtypes-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeInstanceRefreshes API'
  slug: postman-amazon-ec2-auto-scaling-action-describeinstancerefreshes-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeLaunchConfigurations API'
  slug: postman-amazon-ec2-auto-scaling-action-describelaunchconfigurations-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeLifecycleHooks API'
  slug: postman-amazon-ec2-auto-scaling-action-describelifecyclehooks-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeLifecycleHookTypes API'
  slug: postman-amazon-ec2-auto-scaling-action-describelifecyclehooktypes-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeLoadBalancers API'
  slug: postman-amazon-ec2-auto-scaling-action-describeloadbalancers-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeLoadBalancerTargetGroups API'
  slug: postman-amazon-ec2-auto-scaling-action-describeloadbalancertargetgroups-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeMetricCollectionTypes API'
  slug: postman-amazon-ec2-auto-scaling-action-describemetriccollectiontypes-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeNotificationConfigurations API'
  slug: postman-amazon-ec2-auto-scaling-action-describenotificationconfigurations-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribePolicies API'
  slug: postman-amazon-ec2-auto-scaling-action-describepolicies-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeScalingActivities API'
  slug: postman-amazon-ec2-auto-scaling-action-describescalingactivities-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeScalingProcessTypes API'
  slug: postman-amazon-ec2-auto-scaling-action-describescalingprocesstypes-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeScheduledActions API'
  slug: postman-amazon-ec2-auto-scaling-action-describescheduledactions-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeTags API'
  slug: postman-amazon-ec2-auto-scaling-action-describetags-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeTerminationPolicyTypes API'
  slug: postman-amazon-ec2-auto-scaling-action-describeterminationpolicytypes-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeTrafficSources API'
  slug: postman-amazon-ec2-auto-scaling-action-describetrafficsources-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeWarmPool API'
  slug: postman-amazon-ec2-auto-scaling-action-describewarmpool-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DetachInstances API'
  slug: postman-amazon-ec2-auto-scaling-action-detachinstances-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DetachLoadBalancers API'
  slug: postman-amazon-ec2-auto-scaling-action-detachloadbalancers-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DetachLoadBalancerTargetGroups API'
  slug: postman-amazon-ec2-auto-scaling-action-detachloadbalancertargetgroups-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DetachTrafficSources API'
  slug: postman-amazon-ec2-auto-scaling-action-detachtrafficsources-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DisableMetricsCollection API'
  slug: postman-amazon-ec2-auto-scaling-action-disablemetricscollection-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=EnableMetricsCollection API'
  slug: postman-amazon-ec2-auto-scaling-action-enablemetricscollection-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=EnterStandby API'
  slug: postman-amazon-ec2-auto-scaling-action-enterstandby-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=ExecutePolicy API'
  slug: postman-amazon-ec2-auto-scaling-action-executepolicy-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=ExitStandby API'
  slug: postman-amazon-ec2-auto-scaling-action-exitstandby-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=GetPredictiveScalingForecast API'
  slug: postman-amazon-ec2-auto-scaling-action-getpredictivescalingforecast-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=PutLifecycleHook API'
  slug: postman-amazon-ec2-auto-scaling-action-putlifecyclehook-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=PutNotificationConfiguration API'
  slug: postman-amazon-ec2-auto-scaling-action-putnotificationconfiguration-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=PutScalingPolicy API'
  slug: postman-amazon-ec2-auto-scaling-action-putscalingpolicy-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=PutScheduledUpdateGroupAction API'
  slug: postman-amazon-ec2-auto-scaling-action-putscheduledupdategroupaction-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=PutWarmPool API'
  slug: postman-amazon-ec2-auto-scaling-action-putwarmpool-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=RecordLifecycleActionHeartbeat API'
  slug: postman-amazon-ec2-auto-scaling-action-recordlifecycleactionheartbeat-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=ResumeProcesses API'
  slug: postman-amazon-ec2-auto-scaling-action-resumeprocesses-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=RollbackInstanceRefresh API'
  slug: postman-amazon-ec2-auto-scaling-action-rollbackinstancerefresh-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=SetDesiredCapacity API'
  slug: postman-amazon-ec2-auto-scaling-action-setdesiredcapacity-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=SetInstanceHealth API'
  slug: postman-amazon-ec2-auto-scaling-action-setinstancehealth-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=SetInstanceProtection API'
  slug: postman-amazon-ec2-auto-scaling-action-setinstanceprotection-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=StartInstanceRefresh API'
  slug: postman-amazon-ec2-auto-scaling-action-startinstancerefresh-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=SuspendProcesses API'
  slug: postman-amazon-ec2-auto-scaling-action-suspendprocesses-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=TerminateInstanceInAutoScalingGroup API'
  slug: postman-amazon-ec2-auto-scaling-action-terminateinstanceinautoscalinggroup-api
- collection_type: postman
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=UpdateAutoScalingGroup API'
  slug: postman-amazon-ec2-auto-scaling-action-updateautoscalinggroup-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=AttachInstances API'
  slug: open-amazon-ec2-auto-scaling-action-attachinstances-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=AttachLoadBalancers API'
  slug: open-amazon-ec2-auto-scaling-action-attachloadbalancers-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=AttachLoadBalancerTargetGroups API'
  slug: open-amazon-ec2-auto-scaling-action-attachloadbalancertargetgroups-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=AttachTrafficSources API'
  slug: open-amazon-ec2-auto-scaling-action-attachtrafficsources-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=BatchDeleteScheduledAction API'
  slug: open-amazon-ec2-auto-scaling-action-batchdeletescheduledaction-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=BatchPutScheduledUpdateGroupAction API'
  slug: open-amazon-ec2-auto-scaling-action-batchputscheduledupdategroupaction-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=CancelInstanceRefresh API'
  slug: open-amazon-ec2-auto-scaling-action-cancelinstancerefresh-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=CompleteLifecycleAction API'
  slug: open-amazon-ec2-auto-scaling-action-completelifecycleaction-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=CreateAutoScalingGroup API'
  slug: open-amazon-ec2-auto-scaling-action-createautoscalinggroup-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=CreateLaunchConfiguration API'
  slug: open-amazon-ec2-auto-scaling-action-createlaunchconfiguration-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=CreateOrUpdateTags API'
  slug: open-amazon-ec2-auto-scaling-action-createorupdatetags-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteAutoScalingGroup API'
  slug: open-amazon-ec2-auto-scaling-action-deleteautoscalinggroup-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteLaunchConfiguration API'
  slug: open-amazon-ec2-auto-scaling-action-deletelaunchconfiguration-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteLifecycleHook API'
  slug: open-amazon-ec2-auto-scaling-action-deletelifecyclehook-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteNotificationConfiguration API'
  slug: open-amazon-ec2-auto-scaling-action-deletenotificationconfiguration-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeletePolicy API'
  slug: open-amazon-ec2-auto-scaling-action-deletepolicy-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteScheduledAction API'
  slug: open-amazon-ec2-auto-scaling-action-deletescheduledaction-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteTags API'
  slug: open-amazon-ec2-auto-scaling-action-deletetags-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DeleteWarmPool API'
  slug: open-amazon-ec2-auto-scaling-action-deletewarmpool-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeAccountLimits API'
  slug: open-amazon-ec2-auto-scaling-action-describeaccountlimits-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeAdjustmentTypes API'
  slug: open-amazon-ec2-auto-scaling-action-describeadjustmenttypes-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeAutoScalingGroups API'
  slug: open-amazon-ec2-auto-scaling-action-describeautoscalinggroups-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeAutoScalingInstances API'
  slug: open-amazon-ec2-auto-scaling-action-describeautoscalinginstances-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeAutoScalingNotificationTypes API'
  slug: open-amazon-ec2-auto-scaling-action-describeautoscalingnotificationtypes-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeInstanceRefreshes API'
  slug: open-amazon-ec2-auto-scaling-action-describeinstancerefreshes-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeLaunchConfigurations API'
  slug: open-amazon-ec2-auto-scaling-action-describelaunchconfigurations-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeLifecycleHooks API'
  slug: open-amazon-ec2-auto-scaling-action-describelifecyclehooks-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeLifecycleHookTypes API'
  slug: open-amazon-ec2-auto-scaling-action-describelifecyclehooktypes-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeLoadBalancers API'
  slug: open-amazon-ec2-auto-scaling-action-describeloadbalancers-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeLoadBalancerTargetGroups API'
  slug: open-amazon-ec2-auto-scaling-action-describeloadbalancertargetgroups-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeMetricCollectionTypes API'
  slug: open-amazon-ec2-auto-scaling-action-describemetriccollectiontypes-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeNotificationConfigurations API'
  slug: open-amazon-ec2-auto-scaling-action-describenotificationconfigurations-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribePolicies API'
  slug: open-amazon-ec2-auto-scaling-action-describepolicies-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeScalingActivities API'
  slug: open-amazon-ec2-auto-scaling-action-describescalingactivities-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeScalingProcessTypes API'
  slug: open-amazon-ec2-auto-scaling-action-describescalingprocesstypes-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeScheduledActions API'
  slug: open-amazon-ec2-auto-scaling-action-describescheduledactions-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeTags API'
  slug: open-amazon-ec2-auto-scaling-action-describetags-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeTerminationPolicyTypes API'
  slug: open-amazon-ec2-auto-scaling-action-describeterminationpolicytypes-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeTrafficSources API'
  slug: open-amazon-ec2-auto-scaling-action-describetrafficsources-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DescribeWarmPool API'
  slug: open-amazon-ec2-auto-scaling-action-describewarmpool-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DetachInstances API'
  slug: open-amazon-ec2-auto-scaling-action-detachinstances-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DetachLoadBalancers API'
  slug: open-amazon-ec2-auto-scaling-action-detachloadbalancers-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DetachLoadBalancerTargetGroups API'
  slug: open-amazon-ec2-auto-scaling-action-detachloadbalancertargetgroups-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DetachTrafficSources API'
  slug: open-amazon-ec2-auto-scaling-action-detachtrafficsources-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=DisableMetricsCollection API'
  slug: open-amazon-ec2-auto-scaling-action-disablemetricscollection-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=EnableMetricsCollection API'
  slug: open-amazon-ec2-auto-scaling-action-enablemetricscollection-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=EnterStandby API'
  slug: open-amazon-ec2-auto-scaling-action-enterstandby-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=ExecutePolicy API'
  slug: open-amazon-ec2-auto-scaling-action-executepolicy-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=ExitStandby API'
  slug: open-amazon-ec2-auto-scaling-action-exitstandby-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=GetPredictiveScalingForecast API'
  slug: open-amazon-ec2-auto-scaling-action-getpredictivescalingforecast-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=PutLifecycleHook API'
  slug: open-amazon-ec2-auto-scaling-action-putlifecyclehook-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=PutNotificationConfiguration API'
  slug: open-amazon-ec2-auto-scaling-action-putnotificationconfiguration-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=PutScalingPolicy API'
  slug: open-amazon-ec2-auto-scaling-action-putscalingpolicy-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=PutScheduledUpdateGroupAction API'
  slug: open-amazon-ec2-auto-scaling-action-putscheduledupdategroupaction-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=PutWarmPool API'
  slug: open-amazon-ec2-auto-scaling-action-putwarmpool-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=RecordLifecycleActionHeartbeat API'
  slug: open-amazon-ec2-auto-scaling-action-recordlifecycleactionheartbeat-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=ResumeProcesses API'
  slug: open-amazon-ec2-auto-scaling-action-resumeprocesses-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=RollbackInstanceRefresh API'
  slug: open-amazon-ec2-auto-scaling-action-rollbackinstancerefresh-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=SetDesiredCapacity API'
  slug: open-amazon-ec2-auto-scaling-action-setdesiredcapacity-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=SetInstanceHealth API'
  slug: open-amazon-ec2-auto-scaling-action-setinstancehealth-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=SetInstanceProtection API'
  slug: open-amazon-ec2-auto-scaling-action-setinstanceprotection-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=StartInstanceRefresh API'
  slug: open-amazon-ec2-auto-scaling-action-startinstancerefresh-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=SuspendProcesses API'
  slug: open-amazon-ec2-auto-scaling-action-suspendprocesses-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=TerminateInstanceInAutoScalingGroup API'
  slug: open-amazon-ec2-auto-scaling-action-terminateinstanceinautoscalinggroup-api
- collection_type: open
  name: 'Auto Scaling #Action=AttachInstances #Action=AttachInstances #Action=UpdateAutoScalingGroup API'
  slug: open-amazon-ec2-auto-scaling-action-updateautoscalinggroup-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/rules/amazon-ec2-auto-scaling-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ec2-auto-scaling-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/vocabulary/amazon-ec2-auto-scaling-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ec2-auto-scaling-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/conformance/amazon-ec2-auto-scaling-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-ec2-auto-scaling-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/rules/amazon-ec2-auto-scaling-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ec2-auto-scaling-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/rules/amazon-ec2-auto-scaling-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ec2-auto-scaling-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/json-ld/amazon-ec2-auto-scaling-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-ec2-auto-scaling-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/data-model/amazon-ec2-auto-scaling-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-ec2-auto-scaling-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/cli/amazon-ec2-auto-scaling-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-ec2-auto-scaling-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/conventions/amazon-ec2-auto-scaling-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-ec2-auto-scaling-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/conventions/amazon-ec2-auto-scaling-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-ec2-auto-scaling-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/lifecycle/amazon-ec2-auto-scaling-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-ec2-auto-scaling-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/errors/amazon-ec2-auto-scaling-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-ec2-auto-scaling-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/llms/amazon-ec2-auto-scaling-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-ec2-auto-scaling-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/well-known/amazon-ec2-auto-scaling-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ec2-auto-scaling-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/well-known/amazon-ec2-auto-scaling-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ec2-auto-scaling-repost-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/well-known/amazon-ec2-auto-scaling-builder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ec2-auto-scaling-builder-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/well-known/amazon-ec2-auto-scaling-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-ec2-auto-scaling-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/hosts/amazon-ec2-auto-scaling-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-ec2-auto-scaling-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/vendors/amazon-ec2-auto-scaling-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-ec2-auto-scaling-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/packages/amazon-ec2-auto-scaling-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-ec2-auto-scaling-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/packages/amazon-ec2-auto-scaling-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-ec2-auto-scaling-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/getting-started/?ref=docs_homepage
- group: commercial
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/plans/amazon-ec2-auto-scaling-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-ec2-auto-scaling-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/rate-limits/amazon-ec2-auto-scaling-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-ec2-auto-scaling-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/finops/amazon-ec2-auto-scaling-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-ec2-auto-scaling-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/ec2/autoscaling/
- group: other
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/capabilities/amazon-ec2-auto-scaling-capability-edges.yml
  title: Amazon EC2 Auto Scaling Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-ec2-auto-scaling-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/agentic-access/amazon-ec2-auto-scaling-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-ec2-auto-scaling-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/security/amazon-ec2-auto-scaling-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-ec2-auto-scaling-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/security/amazon-ec2-auto-scaling-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-ec2-auto-scaling-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/security/amazon-ec2-auto-scaling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-ec2-auto-scaling-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/authentication/amazon-ec2-auto-scaling-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-ec2-auto-scaling-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-ec2-auto-scaling/overview
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/arazzo/amazon-ec2-auto-scaling-audit-launch-configuration-usage-workflow.yml
  title: Amazon EC2 Auto Scaling Audit Launch Configuration Usage
  type: Arazzo
  url: arazzo/amazon-ec2-auto-scaling-audit-launch-configuration-usage-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/arazzo/amazon-ec2-auto-scaling-configure-and-execute-scaling-policy-workflow.yml
  title: Amazon EC2 Auto Scaling Configure and Execute Scaling Policy
  type: Arazzo
  url: arazzo/amazon-ec2-auto-scaling-configure-and-execute-scaling-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/arazzo/amazon-ec2-auto-scaling-decommission-group-and-launch-configuration-workflow.yml
  title: Amazon EC2 Auto Scaling Decommission Group and Launch Configuration
  type: Arazzo
  url: arazzo/amazon-ec2-auto-scaling-decommission-group-and-launch-configuration-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/arazzo/amazon-ec2-auto-scaling-protect-instances-from-scale-in-workflow.yml
  title: Amazon EC2 Auto Scaling Protect Instances From Scale In
  type: Arazzo
  url: arazzo/amazon-ec2-auto-scaling-protect-instances-from-scale-in-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/arazzo/amazon-ec2-auto-scaling-provision-auto-scaling-group-workflow.yml
  title: Amazon EC2 Auto Scaling Provision Auto Scaling Group
  type: Arazzo
  url: arazzo/amazon-ec2-auto-scaling-provision-auto-scaling-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/arazzo/amazon-ec2-auto-scaling-register-lifecycle-hook-and-complete-action-workflow.yml
  title: Amazon EC2 Auto Scaling Register Lifecycle Hook and Complete Action
  type: Arazzo
  url: arazzo/amazon-ec2-auto-scaling-register-lifecycle-hook-and-complete-action-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/arazzo/amazon-ec2-auto-scaling-roll-out-instance-refresh-workflow.yml
  title: Amazon EC2 Auto Scaling Roll Out Instance Refresh
  type: Arazzo
  url: arazzo/amazon-ec2-auto-scaling-roll-out-instance-refresh-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/arazzo/amazon-ec2-auto-scaling-schedule-capacity-change-workflow.yml
  title: Amazon EC2 Auto Scaling Schedule Capacity Change
  type: Arazzo
  url: arazzo/amazon-ec2-auto-scaling-schedule-capacity-change-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/arazzo/amazon-ec2-auto-scaling-set-desired-capacity-and-verify-workflow.yml
  title: Amazon EC2 Auto Scaling Set Desired Capacity and Verify
  type: Arazzo
  url: arazzo/amazon-ec2-auto-scaling-set-desired-capacity-and-verify-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/autoscaling/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/support/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/compute/category/compute/auto-scaling/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/ec2/autoscaling/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-ec2-auto-scaling
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/rules/amazon-ec2-auto-scaling-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-ec2-auto-scaling-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/vocabulary/amazon-ec2-auto-scaling-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ec2-auto-scaling-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/terms/amazon-ec2-auto-scaling-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-ec2-auto-scaling-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/privacy/amazon-ec2-auto-scaling-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-ec2-auto-scaling-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/compliance/amazon-ec2-auto-scaling-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-ec2-auto-scaling-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/eligibility/amazon-ec2-auto-scaling-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-ec2-auto-scaling-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/ai-preferences/amazon-ec2-auto-scaling-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-ec2-auto-scaling-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-ec2-auto-scaling/data-license/amazon-ec2-auto-scaling-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-ec2-auto-scaling-data-license.yml
created: '2026-03-16'
description: Amazon EC2 Auto Scaling helps you maintain application availability and lets you automatically add or remove EC2 instances according to conditions you define. You can use fleet management features to maintain the health and availability of your fleet, and use dynamic and predictive scaling to add or remove EC2 instances to meet demand.
examples:
- key_count: 2
  name: Ec2 Auto Scaling Accelerator Count Request Example
  slug: ec2-auto-scaling-accelerator-count-request-example
- key_count: 0
  name: Ec2 Auto Scaling Accelerator Manufacturer Example
  slug: ec2-auto-scaling-accelerator-manufacturer-example
- key_count: 0
  name: Ec2 Auto Scaling Accelerator Manufacturers Example
  slug: ec2-auto-scaling-accelerator-manufacturers-example
- key_count: 0
  name: Ec2 Auto Scaling Accelerator Name Example
  slug: ec2-auto-scaling-accelerator-name-example
- key_count: 0
  name: Ec2 Auto Scaling Accelerator Names Example
  slug: ec2-auto-scaling-accelerator-names-example
- key_count: 2
  name: Ec2 Auto Scaling Accelerator Total Memory Mi B Request Example
  slug: ec2-auto-scaling-accelerator-total-memory-mi-b-request-example
- key_count: 0
  name: Ec2 Auto Scaling Accelerator Type Example
  slug: ec2-auto-scaling-accelerator-type-example
- key_count: 0
  name: Ec2 Auto Scaling Accelerator Types Example
  slug: ec2-auto-scaling-accelerator-types-example
- key_count: 0
  name: Ec2 Auto Scaling Active Instance Refresh Not Found Fault Example
  slug: ec2-auto-scaling-active-instance-refresh-not-found-fault-example
- key_count: 0
  name: Ec2 Auto Scaling Activities Example
  slug: ec2-auto-scaling-activities-example
- key_count: 2
  name: Ec2 Auto Scaling Activities Type Example
  slug: ec2-auto-scaling-activities-type-example
- key_count: 5
  name: Ec2 Auto Scaling Activity Example
  slug: ec2-auto-scaling-activity-example
- key_count: 0
  name: Ec2 Auto Scaling Activity Ids Example
  slug: ec2-auto-scaling-activity-ids-example
- key_count: 1
  name: Ec2 Auto Scaling Activity Type Example
  slug: ec2-auto-scaling-activity-type-example
- key_count: 1
  name: Ec2 Auto Scaling Adjustment Type Example
  slug: ec2-auto-scaling-adjustment-type-example
- key_count: 0
  name: Ec2 Auto Scaling Adjustment Types Example
  slug: ec2-auto-scaling-adjustment-types-example
- key_count: 2
  name: Ec2 Auto Scaling Alarm Example
  slug: ec2-auto-scaling-alarm-example
- key_count: 0
  name: Ec2 Auto Scaling Alarms Example
  slug: ec2-auto-scaling-alarms-example
- key_count: 0
  name: Ec2 Auto Scaling Allowed Instance Type Example
  slug: ec2-auto-scaling-allowed-instance-type-example
- key_count: 0
  name: Ec2 Auto Scaling Allowed Instance Types Example
  slug: ec2-auto-scaling-allowed-instance-types-example
- key_count: 0
  name: Ec2 Auto Scaling Already Exists Fault Example
  slug: ec2-auto-scaling-already-exists-fault-example
- key_count: 0
  name: Ec2 Auto Scaling Ascii String Max Len255 Example
  slug: ec2-auto-scaling-ascii-string-max-len255-example
- key_count: 0
  name: Ec2 Auto Scaling Associate Public Ip Address Example
  slug: ec2-auto-scaling-associate-public-ip-address-example
- key_count: 2
  name: Ec2 Auto Scaling Attach Instances Query Example
  slug: ec2-auto-scaling-attach-instances-query-example
- key_count: 0
  name: Ec2 Auto Scaling Attach Load Balancer Target Groups Result Type Example
  slug: ec2-auto-scaling-attach-load-balancer-target-groups-result-type-example
- key_count: 2
  name: Ec2 Auto Scaling Attach Load Balancer Target Groups Type Example
  slug: ec2-auto-scaling-attach-load-balancer-target-groups-type-example
- key_count: 0
  name: Ec2 Auto Scaling Attach Load Balancers Result Type Example
  slug: ec2-auto-scaling-attach-load-balancers-result-type-example
- key_count: 2
  name: Ec2 Auto Scaling Attach Load Balancers Type Example
  slug: ec2-auto-scaling-attach-load-balancers-type-example
- key_count: 0
  name: Ec2 Auto Scaling Attach Traffic Sources Result Type Example
  slug: ec2-auto-scaling-attach-traffic-sources-result-type-example
- key_count: 2
  name: Ec2 Auto Scaling Attach Traffic Sources Type Example
  slug: ec2-auto-scaling-attach-traffic-sources-type-example
- key_count: 0
  name: Ec2 Auto Scaling Auto Rollback Example
  slug: ec2-auto-scaling-auto-rollback-example
- key_count: 0
  name: Ec2 Auto Scaling Auto Scaling Group Desired Capacity Example
  slug: ec2-auto-scaling-auto-scaling-group-desired-capacity-example
- key_count: 5
  name: Ec2 Auto Scaling Auto Scaling Group Example
  slug: ec2-auto-scaling-auto-scaling-group-example
- key_count: 0
  name: Ec2 Auto Scaling Auto Scaling Group Max Size Example
  slug: ec2-auto-scaling-auto-scaling-group-max-size-example
- key_count: 0
  name: Ec2 Auto Scaling Auto Scaling Group Min Size Example
  slug: ec2-auto-scaling-auto-scaling-group-min-size-example
- key_count: 0
  name: Ec2 Auto Scaling Auto Scaling Group Names Example
  slug: ec2-auto-scaling-auto-scaling-group-names-example
- key_count: 3
  name: Ec2 Auto Scaling Auto Scaling Group Names Type Example
  slug: ec2-auto-scaling-auto-scaling-group-names-type-example
- key_count: 0
  name: Ec2 Auto Scaling Auto Scaling Group Predicted Capacity Example
  slug: ec2-auto-scaling-auto-scaling-group-predicted-capacity-example
- key_count: 0
  name: Ec2 Auto Scaling Auto Scaling Group State Example
  slug: ec2-auto-scaling-auto-scaling-group-state-example
- key_count: 0
  name: Ec2 Auto Scaling Auto Scaling Groups Example
  slug: ec2-auto-scaling-auto-scaling-groups-example
- key_count: 2
  name: Ec2 Auto Scaling Auto Scaling Groups Type Example
  slug: ec2-auto-scaling-auto-scaling-groups-type-example
- key_count: 5
  name: Ec2 Auto Scaling Auto Scaling Instance Details Example
  slug: ec2-auto-scaling-auto-scaling-instance-details-example
- key_count: 0
  name: Ec2 Auto Scaling Auto Scaling Instances Example
  slug: ec2-auto-scaling-auto-scaling-instances-example
- key_count: 2
  name: Ec2 Auto Scaling Auto Scaling Instances Type Example
  slug: ec2-auto-scaling-auto-scaling-instances-type-example
- key_count: 0
  name: Ec2 Auto Scaling Auto Scaling Notification Types Example
  slug: ec2-auto-scaling-auto-scaling-notification-types-example
- key_count: 0
  name: Ec2 Auto Scaling Availability Zones Example
  slug: ec2-auto-scaling-availability-zones-example
- key_count: 0
  name: Ec2 Auto Scaling Bare Metal Example
  slug: ec2-auto-scaling-bare-metal-example
- key_count: 2
  name: Ec2 Auto Scaling Baseline Ebs Bandwidth Mbps Request Example
  slug: ec2-auto-scaling-baseline-ebs-bandwidth-mbps-request-example
- key_count: 1
  name: Ec2 Auto Scaling Batch Delete Scheduled Action Answer Example
  slug: ec2-auto-scaling-batch-delete-scheduled-action-answer-example
- key_count: 2
  name: Ec2 Auto Scaling Batch Delete Scheduled Action Type Example
  slug: ec2-auto-scaling-batch-delete-scheduled-action-type-example
- key_count: 1
  name: Ec2 Auto Scaling Batch Put Scheduled Update Group Action Answer Example
  slug: ec2-auto-scaling-batch-put-scheduled-update-group-action-answer-example
- key_count: 2
  name: Ec2 Auto Scaling Batch Put Scheduled Update Group Action Type Example
  slug: ec2-auto-scaling-batch-put-scheduled-update-group-action-type-example
- key_count: 0
  name: Ec2 Auto Scaling Block Device Ebs Delete On Termination Example
  slug: ec2-auto-scaling-block-device-ebs-delete-on-termination-example
- key_count: 0
  name: Ec2 Auto Scaling Block Device Ebs Encrypted Example
  slug: ec2-auto-scaling-block-device-ebs-encrypted-example
- key_count: 0
  name: Ec2 Auto Scaling Block Device Ebs Iops Example
  slug: ec2-auto-scaling-block-device-ebs-iops-example
- key_count: 0
  name: Ec2 Auto Scaling Block Device Ebs Throughput Example
  slug: ec2-auto-scaling-block-device-ebs-throughput-example
- key_count: 0
  name: Ec2 Auto Scaling Block Device Ebs Volume Size Example
  slug: ec2-auto-scaling-block-device-ebs-volume-size-example
- key_count: 0
  name: Ec2 Auto Scaling Block Device Ebs Volume Type Example
  slug: ec2-auto-scaling-block-device-ebs-volume-type-example
- key_count: 4
  name: Ec2 Auto Scaling Block Device Mapping Example
  slug: ec2-auto-scaling-block-device-mapping-example
- key_count: 0
  name: Ec2 Auto Scaling Block Device Mappings Example
  slug: ec2-auto-scaling-block-device-mappings-example
- key_count: 0
  name: Ec2 Auto Scaling Burstable Performance Example
  slug: ec2-auto-scaling-burstable-performance-example
- key_count: 1
  name: Ec2 Auto Scaling Cancel Instance Refresh Answer Example
  slug: ec2-auto-scaling-cancel-instance-refresh-answer-example
- key_count: 1
  name: Ec2 Auto Scaling Cancel Instance Refresh Type Example
  slug: ec2-auto-scaling-cancel-instance-refresh-type-example
- key_count: 2
  name: Ec2 Auto Scaling Capacity Forecast Example
  slug: ec2-auto-scaling-capacity-forecast-example
- key_count: 0
  name: Ec2 Auto Scaling Capacity Rebalance Enabled Example
  slug: ec2-auto-scaling-capacity-rebalance-enabled-example
- key_count: 0
  name: Ec2 Auto Scaling Checkpoint Delay Example
  slug: ec2-auto-scaling-checkpoint-delay-example
- key_count: 0
  name: Ec2 Auto Scaling Checkpoint Percentages Example
  slug: ec2-auto-scaling-checkpoint-percentages-example
- key_count: 0
  name: Ec2 Auto Scaling Classic Link Vpc Security Groups Example
  slug: ec2-auto-scaling-classic-link-vpc-security-groups-example
- key_count: 0
  name: Ec2 Auto Scaling Complete Lifecycle Action Answer Example
  slug: ec2-auto-scaling-complete-lifecycle-action-answer-example
- key_count: 5
  name: Ec2 Auto Scaling Complete Lifecycle Action Type Example
  slug: ec2-auto-scaling-complete-lifecycle-action-type-example
- key_count: 0
  name: Ec2 Auto Scaling Context Example
  slug: ec2-auto-scaling-context-example
- key_count: 0
  name: Ec2 Auto Scaling Cooldown Example
  slug: ec2-auto-scaling-cooldown-example
- key_count: 0
  name: Ec2 Auto Scaling Cpu Manufacturer Example
  slug: ec2-auto-scaling-cpu-manufacturer-example
- key_count: 0
  name: Ec2 Auto Scaling Cpu Manufacturers Example
  slug: ec2-auto-scaling-cpu-manufacturers-example
- key_count: 5
  name: Ec2 Auto Scaling Create Auto Scaling Group Type Example
  slug: ec2-auto-scaling-create-auto-scaling-group-type-example
- key_count: 4
  name: Ec2 Auto Scaling Create Launch Configuration Type Example
  slug: ec2-auto-scaling-create-launch-configuration-type-example
- key_count: 1
  name: Ec2 Auto Scaling Create Or Update Tags Type Example
  slug: ec2-auto-scaling-create-or-update-tags-type-example
- key_count: 3
  name: Ec2 Auto Scaling Customized Metric Specification Example
  slug: ec2-auto-scaling-customized-metric-specification-example
- key_count: 0
  name: Ec2 Auto Scaling Default Instance Warmup Example
  slug: ec2-auto-scaling-default-instance-warmup-example
- key_count: 2
  name: Ec2 Auto Scaling Delete Auto Scaling Group Type Example
  slug: ec2-auto-scaling-delete-auto-scaling-group-type-example
- key_count: 0
  name: Ec2 Auto Scaling Delete Lifecycle Hook Answer Example
  slug: ec2-auto-scaling-delete-lifecycle-hook-answer-example
- key_count: 2
  name: Ec2 Auto Scaling Delete Lifecycle Hook Type Example
  slug: ec2-auto-scaling-delete-lifecycle-hook-type-example
- key_count: 2
  name: Ec2 Auto Scaling Delete Notification Configuration Type Example
  slug: ec2-auto-scaling-delete-notification-configuration-type-example
- key_count: 2
  name: Ec2 Auto Scaling Delete Policy Type Example
  slug: ec2-auto-scaling-delete-policy-type-example
- key_count: 2
  name: Ec2 Auto Scaling Delete Scheduled Action Type Example
  slug: ec2-auto-scaling-delete-scheduled-action-type-example
- key_count: 1
  name: Ec2 Auto Scaling Delete Tags Type Example
  slug: ec2-auto-scaling-delete-tags-type-example
- key_count: 0
  name: Ec2 Auto Scaling Delete Warm Pool Answer Example
  slug: ec2-auto-scaling-delete-warm-pool-answer-example
- key_count: 2
  name: Ec2 Auto Scaling Delete Warm Pool Type Example
  slug: ec2-auto-scaling-delete-warm-pool-type-example
- key_count: 3
  name: Ec2 Auto Scaling Describe Account Limits Answer Example
  slug: ec2-auto-scaling-describe-account-limits-answer-example
- key_count: 1
  name: Ec2 Auto Scaling Describe Adjustment Types Answer Example
  slug: ec2-auto-scaling-describe-adjustment-types-answer-example
- key_count: 3
  name: Ec2 Auto Scaling Describe Auto Scaling Instances Type Example
  slug: ec2-auto-scaling-describe-auto-scaling-instances-type-example
- key_count: 1
  name: Ec2 Auto Scaling Describe Auto Scaling Notification Types Answer Example
  slug: ec2-auto-scaling-describe-auto-scaling-notification-types-answer-example
- key_count: 2
  name: Ec2 Auto Scaling Describe Instance Refreshes Answer Example
  slug: ec2-auto-scaling-describe-instance-refreshes-answer-example
- key_count: 4
  name: Ec2 Auto Scaling Describe Instance Refreshes Type Example
  slug: ec2-auto-scaling-describe-instance-refreshes-type-example
- key_count: 1
  name: Ec2 Auto Scaling Describe Lifecycle Hook Types Answer Example
  slug: ec2-auto-scaling-describe-lifecycle-hook-types-answer-example
- key_count: 1
  name: Ec2 Auto Scaling Describe Lifecycle Hooks Answer Example
  slug: ec2-auto-scaling-describe-lifecycle-hooks-answer-example
- key_count: 2
  name: Ec2 Auto Scaling Describe Lifecycle Hooks Type Example
  slug: ec2-auto-scaling-describe-lifecycle-hooks-type-example
- key_count: 3
  name: Ec2 Auto Scaling Describe Load Balancer Target Groups Request Example
  slug: ec2-auto-scaling-describe-load-balancer-target-groups-request-example
- key_count: 2
  name: Ec2 Auto Scaling Describe Load Balancer Target Groups Response Example
  slug: ec2-auto-scaling-describe-load-balancer-target-groups-response-example
- key_count: 3
  name: Ec2 Auto Scaling Describe Load Balancers Request Example
  slug: ec2-auto-scaling-describe-load-balancers-request-example
- key_count: 2
  name: Ec2 Auto Scaling Describe Load Balancers Response Example
  slug: ec2-auto-scaling-describe-load-balancers-response-example
- key_count: 2
  name: Ec2 Auto Scaling Describe Metric Collection Types Answer Example
  slug: ec2-auto-scaling-describe-metric-collection-types-answer-example
- key_count: 2
  name: Ec2 Auto Scaling Describe Notification Configurations Answer Example
  slug: ec2-auto-scaling-describe-notification-configurations-answer-example
- key_count: 3
  name: Ec2 Auto Scaling Describe Notification Configurations Type Example
  slug: ec2-auto-scaling-describe-notification-configurations-type-example
- key_count: 3
  name: Ec2 Auto Scaling Describe Policies Type Example
  slug: ec2-auto-scaling-describe-policies-type-example
- key_count: 3
  name: Ec2 Auto Scaling Describe Scaling Activities Type Example
  slug: ec2-auto-scaling-describe-scaling-activities-type-example
- key_count: 3
  name: Ec2 Auto Scaling Describe Scheduled Actions Type Example
  slug: ec2-auto-scaling-describe-scheduled-actions-type-example
- key_count: 3
  name: Ec2 Auto Scaling Describe Tags Type Example
  slug: ec2-auto-scaling-describe-tags-type-example
- key_count: 1
  name: Ec2 Auto Scaling Describe Termination Policy Types Answer Example
  slug: ec2-auto-scaling-describe-termination-policy-types-answer-example
- key_count: 4
  name: Ec2 Auto Scaling Describe Traffic Sources Request Example
  slug: ec2-auto-scaling-describe-traffic-sources-request-example
- key_count: 2
  name: Ec2 Auto Scaling Describe Traffic Sources Response Example
  slug: ec2-auto-scaling-describe-traffic-sources-response-example
- key_count: 3
  name: Ec2 Auto Scaling Describe Warm Pool Answer Example
  slug: ec2-auto-scaling-describe-warm-pool-answer-example
- key_count: 3
  name: Ec2 Auto Scaling Describe Warm Pool Type Example
  slug: ec2-auto-scaling-describe-warm-pool-type-example
- key_count: 2
  name: Ec2 Auto Scaling Desired Configuration Example
  slug: ec2-auto-scaling-desired-configuration-example
- key_count: 1
  name: Ec2 Auto Scaling Detach Instances Answer Example
  slug: ec2-auto-scaling-detach-instances-answer-example
- key_count: 3
  name: Ec2 Auto Scaling Detach Instances Query Example
  slug: ec2-auto-scaling-detach-instances-query-example
- key_count: 0
  name: Ec2 Auto Scaling Detach Load Balancer Target Groups Result Type Example
  slug: ec2-auto-scaling-detach-load-balancer-target-groups-result-type-example
- key_count: 2
  name: Ec2 Auto Scaling Detach Load Balancer Target Groups Type Example
  slug: ec2-auto-scaling-detach-load-balancer-target-groups-type-example
- key_count: 0
  name: Ec2 Auto Scaling Detach Load Balancers Result Type Example
  slug: ec2-auto-scaling-detach-load-balancers-result-type-example
- key_count: 2
  name: Ec2 Auto Scaling Detach Load Balancers Type Example
  slug: ec2-auto-scaling-detach-load-balancers-type-example
- key_count: 0
  name: Ec2 Auto Scaling Detach Traffic Sources Result Type Example
  slug: ec2-auto-scaling-detach-traffic-sources-result-type-example
- key_count: 2
  name: Ec2 Auto Scaling Detach Traffic Sources Type Example
  slug: ec2-auto-scaling-detach-traffic-sources-type-example
- key_count: 2
  name: Ec2 Auto Scaling Disable Metrics Collection Query Example
  slug: ec2-auto-scaling-disable-metrics-collection-query-example
- key_count: 0
  name: Ec2 Auto Scaling Disable Scale In Example
  slug: ec2-auto-scaling-disable-scale-in-example
- key_count: 3
  name: Ec2 Auto Scaling Ebs Example
  slug: ec2-auto-scaling-ebs-example
- key_count: 0
  name: Ec2 Auto Scaling Ebs Optimized Example
  slug: ec2-auto-scaling-ebs-optimized-example
- key_count: 3
  name: Ec2 Auto Scaling Enable Metrics Collection Query Example
  slug: ec2-auto-scaling-enable-metrics-collection-query-example
- key_count: 2
  name: Ec2 Auto Scaling Enabled Metric Example
  slug: ec2-auto-scaling-enabled-metric-example
- key_count: 0
  name: Ec2 Auto Scaling Enabled Metrics Example
  slug: ec2-auto-scaling-enabled-metrics-example
- key_count: 1
  name: Ec2 Auto Scaling Enter Standby Answer Example
  slug: ec2-auto-scaling-enter-standby-answer-example
- key_count: 3
  name: Ec2 Auto Scaling Enter Standby Query Example
  slug: ec2-auto-scaling-enter-standby-query-example
- key_count: 0
  name: Ec2 Auto Scaling Estimated Instance Warmup Example
  slug: ec2-auto-scaling-estimated-instance-warmup-example
- key_count: 0
  name: Ec2 Auto Scaling Excluded Instance Example
  slug: ec2-auto-scaling-excluded-instance-example
- key_count: 0
  name: Ec2 Auto Scaling Excluded Instance Types Example
  slug: ec2-auto-scaling-excluded-instance-types-example
- key_count: 4
  name: Ec2 Auto Scaling Execute Policy Type Example
  slug: ec2-auto-scaling-execute-policy-type-example
- key_count: 1
  name: Ec2 Auto Scaling Exit Standby Answer Example
  slug: ec2-auto-scaling-exit-standby-answer-example
- key_count: 2
  name: Ec2 Auto Scaling Exit Standby Query Example
  slug: ec2-auto-scaling-exit-standby-query-example
- key_count: 3
  name: Ec2 Auto Scaling Failed Scheduled Update Group Action Request Example
  slug: ec2-auto-scaling-failed-scheduled-update-group-action-request-example
- key_count: 0
  name: Ec2 Auto Scaling Failed Scheduled Update Group Action Requests Example
  slug: ec2-auto-scaling-failed-scheduled-update-group-action-requests-example
- key_count: 2
  name: Ec2 Auto Scaling Filter Example
  slug: ec2-auto-scaling-filter-example
- key_count: 0
  name: Ec2 Auto Scaling Filters Example
  slug: ec2-auto-scaling-filters-example
- key_count: 0
  name: Ec2 Auto Scaling Force Delete Example
  slug: ec2-auto-scaling-force-delete-example
- key_count: 3
  name: Ec2 Auto Scaling Get Predictive Scaling Forecast Answer Example
  slug: ec2-auto-scaling-get-predictive-scaling-forecast-answer-example
- key_count: 4
  name: Ec2 Auto Scaling Get Predictive Scaling Forecast Type Example
  slug: ec2-auto-scaling-get-predictive-scaling-forecast-type-example
- key_count: 0
  name: Ec2 Auto Scaling Global Timeout Example
  slug: ec2-auto-scaling-global-timeout-example
- key_count: 0
  name: Ec2 Auto Scaling Health Check Grace Period Example
  slug: ec2-auto-scaling-health-check-grace-period-example
- key_count: 0
  name: Ec2 Auto Scaling Heartbeat Timeout Example
  slug: ec2-auto-scaling-heartbeat-timeout-example
- key_count: 0
  name: Ec2 Auto Scaling Honor Cooldown Example
  slug: ec2-auto-scaling-honor-cooldown-example
- key_count: 0
  name: Ec2 Auto Scaling Include Deleted Groups Example
  slug: ec2-auto-scaling-include-deleted-groups-example
- key_count: 5
  name: Ec2 Auto Scaling Instance Example
  slug: ec2-auto-scaling-instance-example
- key_count: 0
  name: Ec2 Auto Scaling Instance Generation Example
  slug: ec2-auto-scaling-instance-generation-example
- key_count: 0
  name: Ec2 Auto Scaling Instance Generations Example
  slug: ec2-auto-scaling-instance-generations-example
- key_count: 0
  name: Ec2 Auto Scaling Instance Ids Example
  slug: ec2-auto-scaling-instance-ids-example
- key_count: 0
  name: Ec2 Auto Scaling Instance Metadata Endpoint State Example
  slug: ec2-auto-scaling-instance-metadata-endpoint-state-example
- key_count: 0
  name: Ec2 Auto Scaling Instance Metadata Http Put Response Hop Limit Example
  slug: ec2-auto-scaling-instance-metadata-http-put-response-hop-limit-example
- key_count: 0
  name: Ec2 Auto Scaling Instance Metadata Http Tokens State Example
  slug: ec2-auto-scaling-instance-metadata-http-tokens-state-example
- key_count: 3
  name: Ec2 Auto Scaling Instance Metadata Options Example
  slug: ec2-auto-scaling-instance-metadata-options-example
- key_count: 1
  name: Ec2 Auto Scaling Instance Monitoring Example
  slug: ec2-auto-scaling-instance-monitoring-example
- key_count: 0
  name: Ec2 Auto Scaling Instance Protected Example
  slug: ec2-auto-scaling-instance-protected-example
- key_count: 3
  name: Ec2 Auto Scaling Instance Refresh Example
  slug: ec2-auto-scaling-instance-refresh-example
- key_count: 0
  name: Ec2 Auto Scaling Instance Refresh Ids Example
  slug: ec2-auto-scaling-instance-refresh-ids-example
- key_count: 0
  name: Ec2 Auto Scaling Instance Refresh In Progress Fault Example
  slug: ec2-auto-scaling-instance-refresh-in-progress-fault-example
- key_count: 2
  name: Ec2 Auto Scaling Instance Refresh Live Pool Progress Example
  slug: ec2-auto-scaling-instance-refresh-live-pool-progress-example
- key_count: 2
  name: Ec2 Auto Scaling Instance Refresh Progress Details Example
  slug: ec2-auto-scaling-instance-refresh-progress-details-example
- key_count: 0
  name: Ec2 Auto Scaling Instance Refresh Status Example
  slug: ec2-auto-scaling-instance-refresh-status-example
- key_count: 2
  name: Ec2 Auto Scaling Instance Refresh Warm Pool Progress Example
  slug: ec2-auto-scaling-instance-refresh-warm-pool-progress-example
- key_count: 0
  name: Ec2 Auto Scaling Instance Refreshes Example
  slug: ec2-auto-scaling-instance-refreshes-example
- key_count: 5
  name: Ec2 Auto Scaling Instance Requirements Example
  slug: ec2-auto-scaling-instance-requirements-example
- key_count: 1
  name: Ec2 Auto Scaling Instance Reuse Policy Example
  slug: ec2-auto-scaling-instance-reuse-policy-example
- key_count: 3
  name: Ec2 Auto Scaling Instances Distribution Example
  slug: ec2-auto-scaling-instances-distribution-example
- key_count: 0
  name: Ec2 Auto Scaling Instances Example
  slug: ec2-auto-scaling-instances-example
- key_count: 0
  name: Ec2 Auto Scaling Instances To Update Example
  slug: ec2-auto-scaling-instances-to-update-example
- key_count: 0
  name: Ec2 Auto Scaling Int Percent Example
  slug: ec2-auto-scaling-int-percent-example
- key_count: 0
  name: Ec2 Auto Scaling Invalid Next Token Example
  slug: ec2-auto-scaling-invalid-next-token-example
- key_count: 0
  name: Ec2 Auto Scaling Irreversible Instance Refresh Fault Example
  slug: ec2-auto-scaling-irreversible-instance-refresh-fault-example
- key_count: 5
  name: Ec2 Auto Scaling Launch Configuration Example
  slug: ec2-auto-scaling-launch-configuration-example
- key_count: 1
  name: Ec2 Auto Scaling Launch Configuration Name Type Example
  slug: ec2-auto-scaling-launch-configuration-name-type-example
- key_count: 0
  name: Ec2 Auto Scaling Launch Configuration Names Example
  slug: ec2-auto-scaling-launch-configuration-names-example
- key_count: 3
  name: Ec2 Auto Scaling Launch Configuration Names Type Example
  slug: ec2-auto-scaling-launch-configuration-names-type-example
- key_count: 0
  name: Ec2 Auto Scaling Launch Configurations Example
  slug: ec2-auto-scaling-launch-configurations-example
- key_count: 2
  name: Ec2 Auto Scaling Launch Configurations Type Example
  slug: ec2-auto-scaling-launch-configurations-type-example
- key_count: 2
  name: Ec2 Auto Scaling Launch Template Example
  slug: ec2-auto-scaling-launch-template-example
- key_count: 0
  name: Ec2 Auto Scaling Launch Template Name Example
  slug: ec2-auto-scaling-launch-template-name-example
- key_count: 3
  name: Ec2 Auto Scaling Launch Template Overrides Example
  slug: ec2-auto-scaling-launch-template-overrides-example
- key_count: 3
  name: Ec2 Auto Scaling Launch Template Specification Example
  slug: ec2-auto-scaling-launch-template-specification-example
- key_count: 0
  name: Ec2 Auto Scaling Lifecycle Action Result Example
  slug: ec2-auto-scaling-lifecycle-action-result-example
- key_count: 0
  name: Ec2 Auto Scaling Lifecycle Action Token Example
  slug: ec2-auto-scaling-lifecycle-action-token-example
- key_count: 3
  name: Ec2 Auto Scaling Lifecycle Hook Example
  slug: ec2-auto-scaling-lifecycle-hook-example
- key_count: 0
  name: Ec2 Auto Scaling Lifecycle Hook Names Example
  slug: ec2-auto-scaling-lifecycle-hook-names-example
- key_count: 5
  name: Ec2 Auto Scaling Lifecycle Hook Specification Example
  slug: ec2-auto-scaling-lifecycle-hook-specification-example
- key_count: 0
  name: Ec2 Auto Scaling Lifecycle Hook Specifications Example
  slug: ec2-auto-scaling-lifecycle-hook-specifications-example
- key_count: 0
  name: Ec2 Auto Scaling Lifecycle Hooks Example
  slug: ec2-auto-scaling-lifecycle-hooks-example
- key_count: 0
  name: Ec2 Auto Scaling Lifecycle State Example
  slug: ec2-auto-scaling-lifecycle-state-example
- key_count: 0
  name: Ec2 Auto Scaling Lifecycle Transition Example
  slug: ec2-auto-scaling-lifecycle-transition-example
- key_count: 0
  name: Ec2 Auto Scaling Limit Exceeded Fault Example
  slug: ec2-auto-scaling-limit-exceeded-fault-example
- key_count: 0
  name: Ec2 Auto Scaling Load Balancer Names Example
  slug: ec2-auto-scaling-load-balancer-names-example
- key_count: 2
  name: Ec2 Auto Scaling Load Balancer State Example
  slug: ec2-auto-scaling-load-balancer-state-example
- key_count: 0
  name: Ec2 Auto Scaling Load Balancer States Example
  slug: ec2-auto-scaling-load-balancer-states-example
- key_count: 2
  name: Ec2 Auto Scaling Load Balancer Target Group State Example
  slug: ec2-auto-scaling-load-balancer-target-group-state-example
- key_count: 0
  name: Ec2 Auto Scaling Load Balancer Target Group States Example
  slug: ec2-auto-scaling-load-balancer-target-group-states-example
- key_count: 3
  name: Ec2 Auto Scaling Load Forecast Example
  slug: ec2-auto-scaling-load-forecast-example
- key_count: 0
  name: Ec2 Auto Scaling Load Forecasts Example
  slug: ec2-auto-scaling-load-forecasts-example
- key_count: 0
  name: Ec2 Auto Scaling Local Storage Example
  slug: ec2-auto-scaling-local-storage-example
- key_count: 0
  name: Ec2 Auto Scaling Local Storage Type Example
  slug: ec2-auto-scaling-local-storage-type-example
- key_count: 0
  name: Ec2 Auto Scaling Local Storage Types Example
  slug: ec2-auto-scaling-local-storage-types-example
- key_count: 0
  name: Ec2 Auto Scaling Max Group Prepared Capacity Example
  slug: ec2-auto-scaling-max-group-prepared-capacity-example
- key_count: 0
  name: Ec2 Auto Scaling Max Instance Lifetime Example
  slug: ec2-auto-scaling-max-instance-lifetime-example
- key_count: 0
  name: Ec2 Auto Scaling Max Number Of Auto Scaling Groups Example
  slug: ec2-auto-scaling-max-number-of-auto-scaling-groups-example
- key_count: 0
  name: Ec2 Auto Scaling Max Number Of Launch Configurations Example
  slug: ec2-auto-scaling-max-number-of-launch-configurations-example
- key_count: 0
  name: Ec2 Auto Scaling Max Records Example
  slug: ec2-auto-scaling-max-records-example
- key_count: 2
  name: Ec2 Auto Scaling Memory Gi B Per V Cpu Request Example
  slug: ec2-auto-scaling-memory-gi-b-per-v-cpu-request-example
- key_count: 2
  name: Ec2 Auto Scaling Memory Mi B Request Example
  slug: ec2-auto-scaling-memory-mi-b-request-example
- key_count: 1
  name: Ec2 Auto Scaling Metric Collection Type Example
  slug: ec2-auto-scaling-metric-collection-type-example
- key_count: 0
  name: Ec2 Auto Scaling Metric Collection Types Example
  slug: ec2-auto-scaling-metric-collection-types-example
- key_count: 0
  name: Ec2 Auto Scaling Metric Data Queries Example
  slug: ec2-auto-scaling-metric-data-queries-example
- key_count: 4
  name: Ec2 Auto Scaling Metric Data Query Example
  slug: ec2-auto-scaling-metric-data-query-example
- key_count: 2
  name: Ec2 Auto Scaling Metric Dimension Example
  slug: ec2-auto-scaling-metric-dimension-example
- key_count: 0
  name: Ec2 Auto Scaling Metric Dimension Name Example
  slug: ec2-auto-scaling-metric-dimension-name-example
- key_count: 0
  name: Ec2 Auto Scaling Metric Dimension Value Example
  slug: ec2-auto-scaling-metric-dimension-value-example
- key_count: 0
  name: Ec2 Auto Scaling Metric Dimensions Example
  slug: ec2-auto-scaling-metric-dimensions-example
- key_count: 3
  name: Ec2 Auto Scaling Metric Example
  slug: ec2-auto-scaling-metric-example
- key_count: 1
  name: Ec2 Auto Scaling Metric Granularity Type Example
  slug: ec2-auto-scaling-metric-granularity-type-example
- key_count: 0
  name: Ec2 Auto Scaling Metric Granularity Types Example
  slug: ec2-auto-scaling-metric-granularity-types-example
- key_count: 0
  name: Ec2 Auto Scaling Metric Name Example
  slug: ec2-auto-scaling-metric-name-example
- key_count: 0
  name: Ec2 Auto Scaling Metric Namespace Example
  slug: ec2-auto-scaling-metric-namespace-example
- key_count: 0
  name: Ec2 Auto Scaling Metric Scale Example
  slug: ec2-auto-scaling-metric-scale-example
- key_count: 3
  name: Ec2 Auto Scaling Metric Stat Example
  slug: ec2-auto-scaling-metric-stat-example
- key_count: 0
  name: Ec2 Auto Scaling Metric Statistic Example
  slug: ec2-auto-scaling-metric-statistic-example
- key_count: 0
  name: Ec2 Auto Scaling Metric Type Example
  slug: ec2-auto-scaling-metric-type-example
- key_count: 0
  name: Ec2 Auto Scaling Metric Unit Example
  slug: ec2-auto-scaling-metric-unit-example
- key_count: 0
  name: Ec2 Auto Scaling Metrics Example
  slug: ec2-auto-scaling-metrics-example
- key_count: 0
  name: Ec2 Auto Scaling Min Adjustment Magnitude Example
  slug: ec2-auto-scaling-min-adjustment-magnitude-example
- key_count: 0
  name: Ec2 Auto Scaling Min Adjustment Step Example
  slug: ec2-auto-scaling-min-adjustment-step-example
- key_count: 0
  name: Ec2 Auto Scaling Mixed Instance Spot Price Example
  slug: ec2-auto-scaling-mixed-instance-spot-price-example
- key_count: 2
  name: Ec2 Auto Scaling Mixed Instances Policy Example
  slug: ec2-auto-scaling-mixed-instances-policy-example
- key_count: 0
  name: Ec2 Auto Scaling Monitoring Enabled Example
  slug: ec2-auto-scaling-monitoring-enabled-example
- key_count: 2
  name: Ec2 Auto Scaling Network Bandwidth Gbps Request Example
  slug: ec2-auto-scaling-network-bandwidth-gbps-request-example
- key_count: 2
  name: Ec2 Auto Scaling Network Interface Count Request Example
  slug: ec2-auto-scaling-network-interface-count-request-example
- key_count: 0
  name: Ec2 Auto Scaling No Device Example
  slug: ec2-auto-scaling-no-device-example
- key_count: 0
  name: Ec2 Auto Scaling Non Zero Int Percent Example
  slug: ec2-auto-scaling-non-zero-int-percent-example
- key_count: 3
  name: Ec2 Auto Scaling Notification Configuration Example
  slug: ec2-auto-scaling-notification-configuration-example
- key_count: 0
  name: Ec2 Auto Scaling Notification Configurations Example
  slug: ec2-auto-scaling-notification-configurations-example
- key_count: 0
  name: Ec2 Auto Scaling Notification Target Resource Name Example
  slug: ec2-auto-scaling-notification-target-resource-name-example
- key_count: 0
  name: Ec2 Auto Scaling Nullable Boolean Example
  slug: ec2-auto-scaling-nullable-boolean-example
- key_count: 0
  name: Ec2 Auto Scaling Nullable Positive Double Example
  slug: ec2-auto-scaling-nullable-positive-double-example
- key_count: 0
  name: Ec2 Auto Scaling Nullable Positive Integer Example
  slug: ec2-auto-scaling-nullable-positive-integer-example
- key_count: 0
  name: Ec2 Auto Scaling Number Of Auto Scaling Groups Example
  slug: ec2-auto-scaling-number-of-auto-scaling-groups-example
- key_count: 0
  name: Ec2 Auto Scaling Number Of Launch Configurations Example
  slug: ec2-auto-scaling-number-of-launch-configurations-example
- key_count: 0
  name: Ec2 Auto Scaling On Demand Base Capacity Example
  slug: ec2-auto-scaling-on-demand-base-capacity-example
- key_count: 0
  name: Ec2 Auto Scaling On Demand Percentage Above Base Capacity Example
  slug: ec2-auto-scaling-on-demand-percentage-above-base-capacity-example
- key_count: 0
  name: Ec2 Auto Scaling Overrides Example
  slug: ec2-auto-scaling-overrides-example
- key_count: 2
  name: Ec2 Auto Scaling Policies Type Example
  slug: ec2-auto-scaling-policies-type-example
- key_count: 2
  name: Ec2 Auto Scaling Policy Arn Type Example
  slug: ec2-auto-scaling-policy-arn-type-example
- key_count: 0
  name: Ec2 Auto Scaling Policy Increment Example
  slug: ec2-auto-scaling-policy-increment-example
- key_count: 0
  name: Ec2 Auto Scaling Policy Names Example
  slug: ec2-auto-scaling-policy-names-example
- key_count: 0
  name: Ec2 Auto Scaling Policy Types Example
  slug: ec2-auto-scaling-policy-types-example
- key_count: 0
  name: Ec2 Auto Scaling Predefined Load Metric Type Example
  slug: ec2-auto-scaling-predefined-load-metric-type-example
- key_count: 0
  name: Ec2 Auto Scaling Predefined Metric Pair Type Example
  slug: ec2-auto-scaling-predefined-metric-pair-type-example
- key_count: 2
  name: Ec2 Auto Scaling Predefined Metric Specification Example
  slug: ec2-auto-scaling-predefined-metric-specification-example
- key_count: 0
  name: Ec2 Auto Scaling Predefined Scaling Metric Type Example
  slug: ec2-auto-scaling-predefined-scaling-metric-type-example
- key_count: 4
  name: Ec2 Auto Scaling Predictive Scaling Configuration Example
  slug: ec2-auto-scaling-predictive-scaling-configuration-example
- key_count: 1
  name: Ec2 Auto Scaling Predictive Scaling Customized Capacity Metric Example
  slug: ec2-auto-scaling-predictive-scaling-customized-capacity-metric-example
- key_count: 1
  name: Ec2 Auto Scaling Predictive Scaling Customized Load Metric Example
  slug: ec2-auto-scaling-predictive-scaling-customized-load-metric-example
- key_count: 1
  name: Ec2 Auto Scaling Predictive Scaling Customized Scaling Metric Example
  slug: ec2-auto-scaling-predictive-scaling-customized-scaling-metric-example
- key_count: 0
  name: Ec2 Auto Scaling Predictive Scaling Forecast Timestamps Example
  slug: ec2-auto-scaling-predictive-scaling-forecast-timestamps-example
- key_count: 0
  name: Ec2 Auto Scaling Predictive Scaling Forecast Values Example
  slug: ec2-auto-scaling-predictive-scaling-forecast-values-example
- key_count: 0
  name: Ec2 Auto Scaling Predictive Scaling Max Capacity Breach Behavior Example
  slug: ec2-auto-scaling-predictive-scaling-max-capacity-breach-behavior-example
- key_count: 0
  name: Ec2 Auto Scaling Predictive Scaling Max Capacity Buffer Example
  slug: ec2-auto-scaling-predictive-scaling-max-capacity-buffer-example
- key_count: 4
  name: Ec2 Auto Scaling Predictive Scaling Metric Specification Example
  slug: ec2-auto-scaling-predictive-scaling-metric-specification-example
- key_count: 0
  name: Ec2 Auto Scaling Predictive Scaling Metric Specifications Example
  slug: ec2-auto-scaling-predictive-scaling-metric-specifications-example
- key_count: 0
  name: Ec2 Auto Scaling Predictive Scaling Mode Example
  slug: ec2-auto-scaling-predictive-scaling-mode-example
- key_count: 2
  name: Ec2 Auto Scaling Predictive Scaling Predefined Load Metric Example
  slug: ec2-auto-scaling-predictive-scaling-predefined-load-metric-example
- key_count: 2
  name: Ec2 Auto Scaling Predictive Scaling Predefined Metric Pair Example
  slug: ec2-auto-scaling-predictive-scaling-predefined-metric-pair-example
- key_count: 2
  name: Ec2 Auto Scaling Predictive Scaling Predefined Scaling Metric Example
  slug: ec2-auto-scaling-predictive-scaling-predefined-scaling-metric-example
- key_count: 0
  name: Ec2 Auto Scaling Predictive Scaling Scheduling Buffer Time Example
  slug: ec2-auto-scaling-predictive-scaling-scheduling-buffer-time-example
- key_count: 0
  name: Ec2 Auto Scaling Process Names Example
  slug: ec2-auto-scaling-process-names-example
- key_count: 1
  name: Ec2 Auto Scaling Process Type Example
  slug: ec2-auto-scaling-process-type-example
- key_count: 0
  name: Ec2 Auto Scaling Processes Example
  slug: ec2-auto-scaling-processes-example
- key_count: 1
  name: Ec2 Auto Scaling Processes Type Example
  slug: ec2-auto-scaling-processes-type-example
- key_count: 0
  name: Ec2 Auto Scaling Progress Example
  slug: ec2-auto-scaling-progress-example
- key_count: 0
  name: Ec2 Auto Scaling Propagate At Launch Example
  slug: ec2-auto-scaling-propagate-at-launch-example
- key_count: 0
  name: Ec2 Auto Scaling Protected From Scale In Example
  slug: ec2-auto-scaling-protected-from-scale-in-example
- key_count: 0
  name: Ec2 Auto Scaling Put Lifecycle Hook Answer Example
  slug: ec2-auto-scaling-put-lifecycle-hook-answer-example
- key_count: 5
  name: Ec2 Auto Scaling Put Lifecycle Hook Type Example
  slug: ec2-auto-scaling-put-lifecycle-hook-type-example
- key_count: 3
  name: Ec2 Auto Scaling Put Notification Configuration Type Example
  slug: ec2-auto-scaling-put-notification-configuration-type-example
- key_count: 5
  name: Ec2 Auto Scaling Put Scaling Policy Type Example
  slug: ec2-auto-scaling-put-scaling-policy-type-example
- key_count: 5
  name: Ec2 Auto Scaling Put Scheduled Update Group Action Type Example
  slug: ec2-auto-scaling-put-scheduled-update-group-action-type-example
- key_count: 0
  name: Ec2 Auto Scaling Put Warm Pool Answer Example
  slug: ec2-auto-scaling-put-warm-pool-answer-example
- key_count: 4
  name: Ec2 Auto Scaling Put Warm Pool Type Example
  slug: ec2-auto-scaling-put-warm-pool-type-example
- key_count: 0
  name: Ec2 Auto Scaling Record Lifecycle Action Heartbeat Answer Example
  slug: ec2-auto-scaling-record-lifecycle-action-heartbeat-answer-example
- key_count: 4
  name: Ec2 Auto Scaling Record Lifecycle Action Heartbeat Type Example
  slug: ec2-auto-scaling-record-lifecycle-action-heartbeat-type-example
- key_count: 0
  name: Ec2 Auto Scaling Refresh Instance Warmup Example
  slug: ec2-auto-scaling-refresh-instance-warmup-example
- key_count: 3
  name: Ec2 Auto Scaling Refresh Preferences Example
  slug: ec2-auto-scaling-refresh-preferences-example
- key_count: 0
  name: Ec2 Auto Scaling Refresh Strategy Example
  slug: ec2-auto-scaling-refresh-strategy-example
- key_count: 0
  name: Ec2 Auto Scaling Resource Contention Fault Example
  slug: ec2-auto-scaling-resource-contention-fault-example
- key_count: 0
  name: Ec2 Auto Scaling Resource In Use Fault Example
  slug: ec2-auto-scaling-resource-in-use-fault-example
- key_count: 0
  name: Ec2 Auto Scaling Resource Name Example
  slug: ec2-auto-scaling-resource-name-example
- key_count: 0
  name: Ec2 Auto Scaling Return Data Example
  slug: ec2-auto-scaling-return-data-example
- key_count: 0
  name: Ec2 Auto Scaling Reuse On Scale In Example
  slug: ec2-auto-scaling-reuse-on-scale-in-example
- key_count: 3
  name: Ec2 Auto Scaling Rollback Details Example
  slug: ec2-auto-scaling-rollback-details-example
- key_count: 1
  name: Ec2 Auto Scaling Rollback Instance Refresh Answer Example
  slug: ec2-auto-scaling-rollback-instance-refresh-answer-example
- key_count: 1
  name: Ec2 Auto Scaling Rollback Instance Refresh Type Example
  slug: ec2-auto-scaling-rollback-instance-refresh-type-example
- key_count: 0
  name: Ec2 Auto Scaling Scale In Protected Instances Example
  slug: ec2-auto-scaling-scale-in-protected-instances-example
- key_count: 0
  name: Ec2 Auto Scaling Scaling Activity In Progress Fault Example
  slug: ec2-auto-scaling-scaling-activity-in-progress-fault-example
- key_count: 0
  name: Ec2 Auto Scaling Scaling Activity Status Code Example
  slug: ec2-auto-scaling-scaling-activity-status-code-example
- key_count: 0
  name: Ec2 Auto Scaling Scaling Policies Example
  slug: ec2-auto-scaling-scaling-policies-example
- key_count: 0
  name: Ec2 Auto Scaling Scaling Policy Enabled Example
  slug: ec2-auto-scaling-scaling-policy-enabled-example
- key_count: 3
  name: Ec2 Auto Scaling Scaling Policy Example
  slug: ec2-auto-scaling-scaling-policy-example
- key_count: 2
  name: Ec2 Auto Scaling Scaling Process Query Example
  slug: ec2-auto-scaling-scaling-process-query-example
- key_count: 0
  name: Ec2 Auto Scaling Scheduled Action Names Example
  slug: ec2-auto-scaling-scheduled-action-names-example
- key_count: 2
  name: Ec2 Auto Scaling Scheduled Actions Type Example
  slug: ec2-auto-scaling-scheduled-actions-type-example
- key_count: 3
  name: Ec2 Auto Scaling Scheduled Update Group Action Example
  slug: ec2-auto-scaling-scheduled-update-group-action-example
- key_count: 4
  name: Ec2 Auto Scaling Scheduled Update Group Action Request Example
  slug: ec2-auto-scaling-scheduled-update-group-action-request-example
- key_count: 0
  name: Ec2 Auto Scaling Scheduled Update Group Action Requests Example
  slug: ec2-auto-scaling-scheduled-update-group-action-requests-example
- key_count: 0
  name: Ec2 Auto Scaling Scheduled Update Group Actions Example
  slug: ec2-auto-scaling-scheduled-update-group-actions-example
- key_count: 0
  name: Ec2 Auto Scaling Security Groups Example
  slug: ec2-auto-scaling-security-groups-example
- key_count: 0
  name: Ec2 Auto Scaling Service Linked Role Failure Example
  slug: ec2-auto-scaling-service-linked-role-failure-example
- key_count: 3
  name: Ec2 Auto Scaling Set Desired Capacity Type Example
  slug: ec2-auto-scaling-set-desired-capacity-type-example
- key_count: 3
  name: Ec2 Auto Scaling Set Instance Health Query Example
  slug: ec2-auto-scaling-set-instance-health-query-example
- key_count: 0
  name: Ec2 Auto Scaling Set Instance Protection Answer Example
  slug: ec2-auto-scaling-set-instance-protection-answer-example
- key_count: 3
  name: Ec2 Auto Scaling Set Instance Protection Query Example
  slug: ec2-auto-scaling-set-instance-protection-query-example
- key_count: 0
  name: Ec2 Auto Scaling Should Decrement Desired Capacity Example
  slug: ec2-auto-scaling-should-decrement-desired-capacity-example
- key_count: 0
  name: Ec2 Auto Scaling Should Respect Grace Period Example
  slug: ec2-auto-scaling-should-respect-grace-period-example
- key_count: 0
  name: Ec2 Auto Scaling Skip Matching Example
  slug: ec2-auto-scaling-skip-matching-example
- key_count: 0
  name: Ec2 Auto Scaling Spot Instance Pools Example
  slug: ec2-auto-scaling-spot-instance-pools-example
- key_count: 0
  name: Ec2 Auto Scaling Spot Price Example
  slug: ec2-auto-scaling-spot-price-example
- key_count: 0
  name: Ec2 Auto Scaling Standby Instances Example
  slug: ec2-auto-scaling-standby-instances-example
- key_count: 1
  name: Ec2 Auto Scaling Start Instance Refresh Answer Example
  slug: ec2-auto-scaling-start-instance-refresh-answer-example
- key_count: 4
  name: Ec2 Auto Scaling Start Instance Refresh Type Example
  slug: ec2-auto-scaling-start-instance-refresh-type-example
- key_count: 3
  name: Ec2 Auto Scaling Step Adjustment Example
  slug: ec2-auto-scaling-step-adjustment-example
- key_count: 0
  name: Ec2 Auto Scaling Step Adjustments Example
  slug: ec2-auto-scaling-step-adjustments-example
- key_count: 2
  name: Ec2 Auto Scaling Suspended Process Example
  slug: ec2-auto-scaling-suspended-process-example
- key_count: 0
  name: Ec2 Auto Scaling Suspended Processes Example
  slug: ec2-auto-scaling-suspended-processes-example
- key_count: 3
  name: Ec2 Auto Scaling Tag Description Example
  slug: ec2-auto-scaling-tag-description-example
- key_count: 0
  name: Ec2 Auto Scaling Tag Description List Example
  slug: ec2-auto-scaling-tag-description-list-example
- key_count: 4
  name: Ec2 Auto Scaling Tag Example
  slug: ec2-auto-scaling-tag-example
- key_count: 0
  name: Ec2 Auto Scaling Tag Key Example
  slug: ec2-auto-scaling-tag-key-example
- key_count: 0
  name: Ec2 Auto Scaling Tag Value Example
  slug: ec2-auto-scaling-tag-value-example
- key_count: 0
  name: Ec2 Auto Scaling Tags Example
  slug: ec2-auto-scaling-tags-example
- key_count: 2
  name: Ec2 Auto Scaling Tags Type Example
  slug: ec2-auto-scaling-tags-type-example
- key_count: 0
  name: Ec2 Auto Scaling Target Group Ar Ns Example
  slug: ec2-auto-scaling-target-group-ar-ns-example
- key_count: 4
  name: Ec2 Auto Scaling Target Tracking Configuration Example
  slug: ec2-auto-scaling-target-tracking-configuration-example
- key_count: 0
  name: Ec2 Auto Scaling Target Tracking Metric Data Queries Example
  slug: ec2-auto-scaling-target-tracking-metric-data-queries-example
- key_count: 4
  name: Ec2 Auto Scaling Target Tracking Metric Data Query Example
  slug: ec2-auto-scaling-target-tracking-metric-data-query-example
- key_count: 3
  name: Ec2 Auto Scaling Target Tracking Metric Stat Example
  slug: ec2-auto-scaling-target-tracking-metric-stat-example
- key_count: 2
  name: Ec2 Auto Scaling Terminate Instance In Auto Scaling Group Type Example
  slug: ec2-auto-scaling-terminate-instance-in-auto-scaling-group-type-example
- key_count: 0
  name: Ec2 Auto Scaling Termination Policies Example
  slug: ec2-auto-scaling-termination-policies-example
- key_count: 0
  name: Ec2 Auto Scaling Timestamp Type Example
  slug: ec2-auto-scaling-timestamp-type-example
- key_count: 2
  name: Ec2 Auto Scaling Total Local Storage Gb Request Example
  slug: ec2-auto-scaling-total-local-storage-gb-request-example
- key_count: 2
  name: Ec2 Auto Scaling Traffic Source Identifier Example
  slug: ec2-auto-scaling-traffic-source-identifier-example
- key_count: 3
  name: Ec2 Auto Scaling Traffic Source State Example
  slug: ec2-auto-scaling-traffic-source-state-example
- key_count: 0
  name: Ec2 Auto Scaling Traffic Source States Example
  slug: ec2-auto-scaling-traffic-source-states-example
- key_count: 0
  name: Ec2 Auto Scaling Traffic Sources Example
  slug: ec2-auto-scaling-traffic-sources-example
- key_count: 4
  name: Ec2 Auto Scaling Update Auto Scaling Group Type Example
  slug: ec2-auto-scaling-update-auto-scaling-group-type-example
- key_count: 2
  name: Ec2 Auto Scaling V Cpu Count Request Example
  slug: ec2-auto-scaling-v-cpu-count-request-example
- key_count: 0
  name: Ec2 Auto Scaling Values Example
  slug: ec2-auto-scaling-values-example
- key_count: 3
  name: Ec2 Auto Scaling Warm Pool Configuration Example
  slug: ec2-auto-scaling-warm-pool-configuration-example
- key_count: 0
  name: Ec2 Auto Scaling Warm Pool Min Size Example
  slug: ec2-auto-scaling-warm-pool-min-size-example
- key_count: 0
  name: Ec2 Auto Scaling Warm Pool Size Example
  slug: ec2-auto-scaling-warm-pool-size-example
- key_count: 0
  name: Ec2 Auto Scaling Warm Pool State Example
  slug: ec2-auto-scaling-warm-pool-state-example
- key_count: 0
  name: Ec2 Auto Scaling Warm Pool Status Example
  slug: ec2-auto-scaling-warm-pool-status-example
- key_count: 0
  name: Ec2 Auto Scaling Xml String Example
  slug: ec2-auto-scaling-xml-string-example
- key_count: 0
  name: Ec2 Auto Scaling Xml String Max Len1023 Example
  slug: ec2-auto-scaling-xml-string-max-len1023-example
- key_count: 0
  name: Ec2 Auto Scaling Xml String Max Len1600 Example
  slug: ec2-auto-scaling-xml-string-max-len1600-example
- key_count: 0
  name: Ec2 Auto Scaling Xml String Max Len19 Example
  slug: ec2-auto-scaling-xml-string-max-len19-example
- key_count: 0
  name: Ec2 Auto Scaling Xml String Max Len2047 Example
  slug: ec2-auto-scaling-xml-string-max-len2047-example
- key_count: 0
  name: Ec2 Auto Scaling Xml String Max Len255 Example
  slug: ec2-auto-scaling-xml-string-max-len255-example
- key_count: 0
  name: Ec2 Auto Scaling Xml String Max Len32 Example
  slug: ec2-auto-scaling-xml-string-max-len32-example
- key_count: 0
  name: Ec2 Auto Scaling Xml String Max Len511 Example
  slug: ec2-auto-scaling-xml-string-max-len511-example
- key_count: 0
  name: Ec2 Auto Scaling Xml String Max Len64 Example
  slug: ec2-auto-scaling-xml-string-max-len64-example
- key_count: 0
  name: Ec2 Auto Scaling Xml String Metric Label Example
  slug: ec2-auto-scaling-xml-string-metric-label-example
- key_count: 0
  name: Ec2 Auto Scaling Xml String Metric Stat Example
  slug: ec2-auto-scaling-xml-string-metric-stat-example
- key_count: 0
  name: Ec2 Auto Scaling Xml String User Data Example
  slug: ec2-auto-scaling-xml-string-user-data-example
features:
- description: Automatically scales EC2 capacity up or down in response to real-time demand using target tracking, step, or simple scaling policies.
  name: Dynamic Scaling
- description: Uses machine learning to forecast future demand and proactively adds EC2 instances ahead of anticipated load spikes.
  name: Predictive Scaling
- description: Scales capacity at pre-defined times based on predictable load patterns or business cycles.
  name: Scheduled Scaling
- description: Automatically detects and replaces unhealthy instances to maintain application availability and fleet health.
  name: Fleet Management
- description: Gradually updates EC2 instances in an Auto Scaling group with new AMIs or launch template versions.
  name: Instance Refresh
- description: Pre-initializes EC2 instances to reduce latency for scale-out events by keeping a pool of instances in a stopped or running state.
  name: Warm Pools
- description: Combines On-Demand and Spot instances with multiple instance types for cost optimization and availability.
  name: Mixed Instances Policy
- description: Pauses instance launch or termination to perform custom actions such as installing software or draining connections.
  name: Lifecycle Hooks
finops:
- has_sources: true
  method: derived
  name: Amazon EC2 Auto Scaling Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-ec2-auto-scaling-finops
  template: true
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Launches and terminates EC2 instances based on scaling policies and schedules.
  name: Amazon EC2
- description: Uses CloudWatch metrics and alarms to trigger dynamic scaling policies automatically.
  name: Amazon CloudWatch
- description: Automatically registers new instances with load balancers and deregisters terminated instances.
  name: Elastic Load Balancing
- description: Integrates with Systems Manager for instance configuration and patch management during lifecycle hooks.
  name: AWS Systems Manager
- description: Sends notifications for scaling events, instance launches, and terminations via SNS topics.
  name: Amazon SNS
- description: Works with Cost Explorer and Budgets to monitor and optimize spend on Auto Scaling fleets.
  name: AWS Cost Management
json_schemas:
- name: AttachLoadBalancerTargetGroupsResultType
  property_count: 0
  slug: amazon-ec2-auto-scaling-attach-load-balancer-target-groups-result-type
- name: AttachLoadBalancerTargetGroupsType
  property_count: 2
  slug: amazon-ec2-auto-scaling-attach-load-balancer-target-groups-type
- name: AttachLoadBalancersResultType
  property_count: 0
  slug: amazon-ec2-auto-scaling-attach-load-balancers-result-type
- name: AttachLoadBalancersType
  property_count: 2
  slug: amazon-ec2-auto-scaling-attach-load-balancers-type
- name: AttachTrafficSourcesResultType
  property_count: 0
  slug: amazon-ec2-auto-scaling-attach-traffic-sources-result-type
- name: AttachTrafficSourcesType
  property_count: 3
  slug: amazon-ec2-auto-scaling-attach-traffic-sources-type
- name: AutoScalingGroupNamesType
  property_count: 6
  slug: amazon-ec2-auto-scaling-auto-scaling-group-names-type
- name: AutoScalingGroupsType
  property_count: 2
  slug: amazon-ec2-auto-scaling-auto-scaling-groups-type
- name: BatchDeleteScheduledActionAnswer
  property_count: 1
  slug: amazon-ec2-auto-scaling-batch-delete-scheduled-action-answer
- name: BatchDeleteScheduledActionType
  property_count: 2
  slug: amazon-ec2-auto-scaling-batch-delete-scheduled-action-type
- name: CreateAutoScalingGroupType
  property_count: 36
  slug: amazon-ec2-auto-scaling-create-auto-scaling-group-type
- name: CreateLaunchConfigurationType
  property_count: 19
  slug: amazon-ec2-auto-scaling-create-launch-configuration-type
- name: CreateScalingPlanRequest
  property_count: 3
  slug: amazon-ec2-auto-scaling-create-scaling-plan-request
- name: CreateScalingPlanResponse
  property_count: 1
  slug: amazon-ec2-auto-scaling-create-scaling-plan-response
- name: DeleteAutoScalingGroupType
  property_count: 2
  slug: amazon-ec2-auto-scaling-delete-auto-scaling-group-type
- name: DeleteLifecycleHookAnswer
  property_count: 0
  slug: amazon-ec2-auto-scaling-delete-lifecycle-hook-answer
- name: DeleteLifecycleHookType
  property_count: 2
  slug: amazon-ec2-auto-scaling-delete-lifecycle-hook-type
- name: DeleteNotificationConfigurationType
  property_count: 2
  slug: amazon-ec2-auto-scaling-delete-notification-configuration-type
- name: DeletePolicyType
  property_count: 2
  slug: amazon-ec2-auto-scaling-delete-policy-type
- name: DeleteScalingPlanRequest
  property_count: 2
  slug: amazon-ec2-auto-scaling-delete-scaling-plan-request
- name: DeleteScheduledActionType
  property_count: 2
  slug: amazon-ec2-auto-scaling-delete-scheduled-action-type
- name: DescribeAutoScalingInstancesType
  property_count: 4
  slug: amazon-ec2-auto-scaling-describe-auto-scaling-instances-type
- name: DescribeLifecycleHooksAnswer
  property_count: 1
  slug: amazon-ec2-auto-scaling-describe-lifecycle-hooks-answer
- name: DescribeLifecycleHooksType
  property_count: 2
  slug: amazon-ec2-auto-scaling-describe-lifecycle-hooks-type
- name: DescribeLoadBalancerTargetGroupsRequest
  property_count: 3
  slug: amazon-ec2-auto-scaling-describe-load-balancer-target-groups-request
- name: DescribeLoadBalancerTargetGroupsResponse
  property_count: 2
  slug: amazon-ec2-auto-scaling-describe-load-balancer-target-groups-response
- name: DescribeLoadBalancersRequest
  property_count: 3
  slug: amazon-ec2-auto-scaling-describe-load-balancers-request
- name: DescribeLoadBalancersResponse
  property_count: 2
  slug: amazon-ec2-auto-scaling-describe-load-balancers-response
- name: DescribeNotificationConfigurationsAnswer
  property_count: 2
  slug: amazon-ec2-auto-scaling-describe-notification-configurations-answer
- name: DescribeNotificationConfigurationsType
  property_count: 4
  slug: amazon-ec2-auto-scaling-describe-notification-configurations-type
- name: DescribePoliciesType
  property_count: 6
  slug: amazon-ec2-auto-scaling-describe-policies-type
- name: DescribeScalingActivitiesType
  property_count: 7
  slug: amazon-ec2-auto-scaling-describe-scaling-activities-type
- name: DescribeScalingPlansRequest
  property_count: 5
  slug: amazon-ec2-auto-scaling-describe-scaling-plans-request
- name: DescribeScalingPlansResponse
  property_count: 2
  slug: amazon-ec2-auto-scaling-describe-scaling-plans-response
- name: DescribeScheduledActionsType
  property_count: 7
  slug: amazon-ec2-auto-scaling-describe-scheduled-actions-type
- name: DescribeTrafficSourcesRequest
  property_count: 4
  slug: amazon-ec2-auto-scaling-describe-traffic-sources-request
- name: DescribeTrafficSourcesResponse
  property_count: 2
  slug: amazon-ec2-auto-scaling-describe-traffic-sources-response
- name: DescribeWarmPoolAnswer
  property_count: 3
  slug: amazon-ec2-auto-scaling-describe-warm-pool-answer
- name: DetachLoadBalancerTargetGroupsResultType
  property_count: 0
  slug: amazon-ec2-auto-scaling-detach-load-balancer-target-groups-result-type
- name: DetachLoadBalancerTargetGroupsType
  property_count: 2
  slug: amazon-ec2-auto-scaling-detach-load-balancer-target-groups-type
- name: DetachLoadBalancersResultType
  property_count: 0
  slug: amazon-ec2-auto-scaling-detach-load-balancers-result-type
- name: DetachLoadBalancersType
  property_count: 2
  slug: amazon-ec2-auto-scaling-detach-load-balancers-type
- name: DetachTrafficSourcesResultType
  property_count: 0
  slug: amazon-ec2-auto-scaling-detach-traffic-sources-result-type
- name: DetachTrafficSourcesType
  property_count: 2
  slug: amazon-ec2-auto-scaling-detach-traffic-sources-type
- name: ExecutePolicyType
  property_count: 5
  slug: amazon-ec2-auto-scaling-execute-policy-type
- name: GetScalingPlanResourceForecastDataRequest
  property_count: 8
  slug: amazon-ec2-auto-scaling-get-scaling-plan-resource-forecast-data-request
- name: LaunchConfigurationNameType
  property_count: 1
  slug: amazon-ec2-auto-scaling-launch-configuration-name-type
- name: LaunchConfigurationNamesType
  property_count: 3
  slug: amazon-ec2-auto-scaling-launch-configuration-names-type
- name: LaunchConfigurationsType
  property_count: 2
  slug: amazon-ec2-auto-scaling-launch-configurations-type
- name: LaunchInstancesRequest
  property_count: 7
  slug: amazon-ec2-auto-scaling-launch-instances-request
- name: PoliciesType
  property_count: 2
  slug: amazon-ec2-auto-scaling-policies-type
- name: PutLifecycleHookAnswer
  property_count: 0
  slug: amazon-ec2-auto-scaling-put-lifecycle-hook-answer
- name: PutLifecycleHookType
  property_count: 8
  slug: amazon-ec2-auto-scaling-put-lifecycle-hook-type
- name: PutNotificationConfigurationType
  property_count: 3
  slug: amazon-ec2-auto-scaling-put-notification-configuration-type
- name: PutScalingPolicyType
  property_count: 14
  slug: amazon-ec2-auto-scaling-put-scaling-policy-type
- name: PutScheduledUpdateGroupActionType
  property_count: 10
  slug: amazon-ec2-auto-scaling-put-scheduled-update-group-action-type
- name: PutWarmPoolType
  property_count: 5
  slug: amazon-ec2-auto-scaling-put-warm-pool-type
- name: ScheduledActionsType
  property_count: 2
  slug: amazon-ec2-auto-scaling-scheduled-actions-type
- name: UpdateAutoScalingGroupType
  property_count: 29
  slug: amazon-ec2-auto-scaling-update-auto-scaling-group-type
- name: UpdateScalingPlanRequest
  property_count: 4
  slug: amazon-ec2-auto-scaling-update-scaling-plan-request
- name: AcceleratorCountRequest
  property_count: 2
  slug: ec2-auto-scaling-accelerator-count-request
- name: AcceleratorManufacturer
  property_count: 0
  slug: ec2-auto-scaling-accelerator-manufacturer
- name: AcceleratorManufacturers
  property_count: 0
  slug: ec2-auto-scaling-accelerator-manufacturers
- name: AcceleratorName
  property_count: 0
  slug: ec2-auto-scaling-accelerator-name
- name: AcceleratorNames
  property_count: 0
  slug: ec2-auto-scaling-accelerator-names
- name: AcceleratorTotalMemoryMiBRequest
  property_count: 2
  slug: ec2-auto-scaling-accelerator-total-memory-mi-b-request
- name: AcceleratorType
  property_count: 0
  slug: ec2-auto-scaling-accelerator-type
- name: AcceleratorTypes
  property_count: 0
  slug: ec2-auto-scaling-accelerator-types
- name: ActiveInstanceRefreshNotFoundFault
  property_count: 0
  slug: ec2-auto-scaling-active-instance-refresh-not-found-fault
- name: Activities
  property_count: 0
  slug: ec2-auto-scaling-activities
- name: ActivitiesType
  property_count: 2
  slug: ec2-auto-scaling-activities-type
- name: ActivityIds
  property_count: 0
  slug: ec2-auto-scaling-activity-ids
- name: Activity
  property_count: 12
  slug: ec2-auto-scaling-activity
- name: ActivityType
  property_count: 1
  slug: ec2-auto-scaling-activity-type
- name: AdjustmentType
  property_count: 1
  slug: ec2-auto-scaling-adjustment-type
- name: AdjustmentTypes
  property_count: 0
  slug: ec2-auto-scaling-adjustment-types
- name: Alarm
  property_count: 2
  slug: ec2-auto-scaling-alarm
- name: Alarms
  property_count: 0
  slug: ec2-auto-scaling-alarms
- name: AllowedInstanceType
  property_count: 0
  slug: ec2-auto-scaling-allowed-instance-type
- name: AllowedInstanceTypes
  property_count: 0
  slug: ec2-auto-scaling-allowed-instance-types
- name: AlreadyExistsFault
  property_count: 0
  slug: ec2-auto-scaling-already-exists-fault
- name: AsciiStringMaxLen255
  property_count: 0
  slug: ec2-auto-scaling-ascii-string-max-len255
- name: AssociatePublicIpAddress
  property_count: 0
  slug: ec2-auto-scaling-associate-public-ip-address
- name: AttachInstancesQuery
  property_count: 2
  slug: ec2-auto-scaling-attach-instances-query
- name: AttachLoadBalancerTargetGroupsResultType
  property_count: 0
  slug: ec2-auto-scaling-attach-load-balancer-target-groups-result-type
- name: AttachLoadBalancerTargetGroupsType
  property_count: 2
  slug: ec2-auto-scaling-attach-load-balancer-target-groups-type
- name: AttachLoadBalancersResultType
  property_count: 0
  slug: ec2-auto-scaling-attach-load-balancers-result-type
- name: AttachLoadBalancersType
  property_count: 2
  slug: ec2-auto-scaling-attach-load-balancers-type
- name: AttachTrafficSourcesResultType
  property_count: 0
  slug: ec2-auto-scaling-attach-traffic-sources-result-type
- name: AttachTrafficSourcesType
  property_count: 2
  slug: ec2-auto-scaling-attach-traffic-sources-type
- name: AutoRollback
  property_count: 0
  slug: ec2-auto-scaling-auto-rollback
- name: AutoScalingGroupDesiredCapacity
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-group-desired-capacity
- name: AutoScalingGroupMaxSize
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-group-max-size
- name: AutoScalingGroupMinSize
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-group-min-size
- name: AutoScalingGroupNames
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-group-names
- name: AutoScalingGroupNamesType
  property_count: 4
  slug: ec2-auto-scaling-auto-scaling-group-names-type
- name: AutoScalingGroupPredictedCapacity
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-group-predicted-capacity
- name: AutoScalingGroup
  property_count: 34
  slug: ec2-auto-scaling-auto-scaling-group
- name: AutoScalingGroupState
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-group-state
- name: AutoScalingGroups
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-groups
- name: AutoScalingGroupsType
  property_count: 2
  slug: ec2-auto-scaling-auto-scaling-groups-type
- name: AutoScalingInstanceDetails
  property_count: 10
  slug: ec2-auto-scaling-auto-scaling-instance-details
- name: AutoScalingInstances
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-instances
- name: AutoScalingInstancesType
  property_count: 2
  slug: ec2-auto-scaling-auto-scaling-instances-type
- name: AutoScalingNotificationTypes
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-notification-types
- name: AvailabilityZones
  property_count: 0
  slug: ec2-auto-scaling-availability-zones
- name: BareMetal
  property_count: 0
  slug: ec2-auto-scaling-bare-metal
- name: BaselineEbsBandwidthMbpsRequest
  property_count: 2
  slug: ec2-auto-scaling-baseline-ebs-bandwidth-mbps-request
- name: BatchDeleteScheduledActionAnswer
  property_count: 1
  slug: ec2-auto-scaling-batch-delete-scheduled-action-answer
- name: BatchDeleteScheduledActionType
  property_count: 2
  slug: ec2-auto-scaling-batch-delete-scheduled-action-type
- name: BatchPutScheduledUpdateGroupActionAnswer
  property_count: 1
  slug: ec2-auto-scaling-batch-put-scheduled-update-group-action-answer
- name: BatchPutScheduledUpdateGroupActionType
  property_count: 2
  slug: ec2-auto-scaling-batch-put-scheduled-update-group-action-type
- name: BlockDeviceEbsDeleteOnTermination
  property_count: 0
  slug: ec2-auto-scaling-block-device-ebs-delete-on-termination
- name: BlockDeviceEbsEncrypted
  property_count: 0
  slug: ec2-auto-scaling-block-device-ebs-encrypted
- name: BlockDeviceEbsIops
  property_count: 0
  slug: ec2-auto-scaling-block-device-ebs-iops
- name: BlockDeviceEbsThroughput
  property_count: 0
  slug: ec2-auto-scaling-block-device-ebs-throughput
- name: BlockDeviceEbsVolumeSize
  property_count: 0
  slug: ec2-auto-scaling-block-device-ebs-volume-size
- name: BlockDeviceEbsVolumeType
  property_count: 0
  slug: ec2-auto-scaling-block-device-ebs-volume-type
- name: BlockDeviceMapping
  property_count: 4
  slug: ec2-auto-scaling-block-device-mapping
- name: BlockDeviceMappings
  property_count: 0
  slug: ec2-auto-scaling-block-device-mappings
- name: BurstablePerformance
  property_count: 0
  slug: ec2-auto-scaling-burstable-performance
- name: CancelInstanceRefreshAnswer
  property_count: 1
  slug: ec2-auto-scaling-cancel-instance-refresh-answer
- name: CancelInstanceRefreshType
  property_count: 1
  slug: ec2-auto-scaling-cancel-instance-refresh-type
- name: CapacityForecast
  property_count: 2
  slug: ec2-auto-scaling-capacity-forecast
- name: CapacityRebalanceEnabled
  property_count: 0
  slug: ec2-auto-scaling-capacity-rebalance-enabled
- name: CheckpointDelay
  property_count: 0
  slug: ec2-auto-scaling-checkpoint-delay
- name: CheckpointPercentages
  property_count: 0
  slug: ec2-auto-scaling-checkpoint-percentages
- name: ClassicLinkVPCSecurityGroups
  property_count: 0
  slug: ec2-auto-scaling-classic-link-vpc-security-groups
- name: CompleteLifecycleActionAnswer
  property_count: 0
  slug: ec2-auto-scaling-complete-lifecycle-action-answer
- name: CompleteLifecycleActionType
  property_count: 5
  slug: ec2-auto-scaling-complete-lifecycle-action-type
- name: Context
  property_count: 0
  slug: ec2-auto-scaling-context
- name: Cooldown
  property_count: 0
  slug: ec2-auto-scaling-cooldown
- name: CpuManufacturer
  property_count: 0
  slug: ec2-auto-scaling-cpu-manufacturer
- name: CpuManufacturers
  property_count: 0
  slug: ec2-auto-scaling-cpu-manufacturers
- name: CreateAutoScalingGroupType
  property_count: 27
  slug: ec2-auto-scaling-create-auto-scaling-group-type
- name: CreateLaunchConfigurationType
  property_count: 19
  slug: ec2-auto-scaling-create-launch-configuration-type
- name: CreateOrUpdateTagsType
  property_count: 1
  slug: ec2-auto-scaling-create-or-update-tags-type
- name: CustomizedMetricSpecification
  property_count: 6
  slug: ec2-auto-scaling-customized-metric-specification
- name: DefaultInstanceWarmup
  property_count: 0
  slug: ec2-auto-scaling-default-instance-warmup
- name: DeleteAutoScalingGroupType
  property_count: 2
  slug: ec2-auto-scaling-delete-auto-scaling-group-type
- name: DeleteLifecycleHookAnswer
  property_count: 0
  slug: ec2-auto-scaling-delete-lifecycle-hook-answer
- name: DeleteLifecycleHookType
  property_count: 2
  slug: ec2-auto-scaling-delete-lifecycle-hook-type
- name: DeleteNotificationConfigurationType
  property_count: 2
  slug: ec2-auto-scaling-delete-notification-configuration-type
- name: DeletePolicyType
  property_count: 2
  slug: ec2-auto-scaling-delete-policy-type
- name: DeleteScheduledActionType
  property_count: 2
  slug: ec2-auto-scaling-delete-scheduled-action-type
- name: DeleteTagsType
  property_count: 1
  slug: ec2-auto-scaling-delete-tags-type
- name: DeleteWarmPoolAnswer
  property_count: 0
  slug: ec2-auto-scaling-delete-warm-pool-answer
- name: DeleteWarmPoolType
  property_count: 2
  slug: ec2-auto-scaling-delete-warm-pool-type
- name: DescribeAccountLimitsAnswer
  property_count: 4
  slug: ec2-auto-scaling-describe-account-limits-answer
- name: DescribeAdjustmentTypesAnswer
  property_count: 1
  slug: ec2-auto-scaling-describe-adjustment-types-answer
- name: DescribeAutoScalingInstancesType
  property_count: 3
  slug: ec2-auto-scaling-describe-auto-scaling-instances-type
- name: DescribeAutoScalingNotificationTypesAnswer
  property_count: 1
  slug: ec2-auto-scaling-describe-auto-scaling-notification-types-answer
- name: DescribeInstanceRefreshesAnswer
  property_count: 2
  slug: ec2-auto-scaling-describe-instance-refreshes-answer
- name: DescribeInstanceRefreshesType
  property_count: 4
  slug: ec2-auto-scaling-describe-instance-refreshes-type
- name: DescribeLifecycleHookTypesAnswer
  property_count: 1
  slug: ec2-auto-scaling-describe-lifecycle-hook-types-answer
- name: DescribeLifecycleHooksAnswer
  property_count: 1
  slug: ec2-auto-scaling-describe-lifecycle-hooks-answer
- name: DescribeLifecycleHooksType
  property_count: 2
  slug: ec2-auto-scaling-describe-lifecycle-hooks-type
- name: DescribeLoadBalancerTargetGroupsRequest
  property_count: 3
  slug: ec2-auto-scaling-describe-load-balancer-target-groups-request
- name: DescribeLoadBalancerTargetGroupsResponse
  property_count: 2
  slug: ec2-auto-scaling-describe-load-balancer-target-groups-response
- name: DescribeLoadBalancersRequest
  property_count: 3
  slug: ec2-auto-scaling-describe-load-balancers-request
- name: DescribeLoadBalancersResponse
  property_count: 2
  slug: ec2-auto-scaling-describe-load-balancers-response
- name: DescribeMetricCollectionTypesAnswer
  property_count: 2
  slug: ec2-auto-scaling-describe-metric-collection-types-answer
- name: DescribeNotificationConfigurationsAnswer
  property_count: 2
  slug: ec2-auto-scaling-describe-notification-configurations-answer
- name: DescribeNotificationConfigurationsType
  property_count: 3
  slug: ec2-auto-scaling-describe-notification-configurations-type
- name: DescribePoliciesType
  property_count: 5
  slug: ec2-auto-scaling-describe-policies-type
- name: DescribeScalingActivitiesType
  property_count: 5
  slug: ec2-auto-scaling-describe-scaling-activities-type
- name: DescribeScheduledActionsType
  property_count: 6
  slug: ec2-auto-scaling-describe-scheduled-actions-type
- name: DescribeTagsType
  property_count: 3
  slug: ec2-auto-scaling-describe-tags-type
- name: DescribeTerminationPolicyTypesAnswer
  property_count: 1
  slug: ec2-auto-scaling-describe-termination-policy-types-answer
- name: DescribeTrafficSourcesRequest
  property_count: 4
  slug: ec2-auto-scaling-describe-traffic-sources-request
- name: DescribeTrafficSourcesResponse
  property_count: 2
  slug: ec2-auto-scaling-describe-traffic-sources-response
- name: DescribeWarmPoolAnswer
  property_count: 3
  slug: ec2-auto-scaling-describe-warm-pool-answer
- name: DescribeWarmPoolType
  property_count: 3
  slug: ec2-auto-scaling-describe-warm-pool-type
- name: DesiredConfiguration
  property_count: 2
  slug: ec2-auto-scaling-desired-configuration
- name: DetachInstancesAnswer
  property_count: 1
  slug: ec2-auto-scaling-detach-instances-answer
- name: DetachInstancesQuery
  property_count: 3
  slug: ec2-auto-scaling-detach-instances-query
- name: DetachLoadBalancerTargetGroupsResultType
  property_count: 0
  slug: ec2-auto-scaling-detach-load-balancer-target-groups-result-type
- name: DetachLoadBalancerTargetGroupsType
  property_count: 2
  slug: ec2-auto-scaling-detach-load-balancer-target-groups-type
- name: DetachLoadBalancersResultType
  property_count: 0
  slug: ec2-auto-scaling-detach-load-balancers-result-type
- name: DetachLoadBalancersType
  property_count: 2
  slug: ec2-auto-scaling-detach-load-balancers-type
- name: DetachTrafficSourcesResultType
  property_count: 0
  slug: ec2-auto-scaling-detach-traffic-sources-result-type
- name: DetachTrafficSourcesType
  property_count: 2
  slug: ec2-auto-scaling-detach-traffic-sources-type
- name: DisableMetricsCollectionQuery
  property_count: 2
  slug: ec2-auto-scaling-disable-metrics-collection-query
- name: DisableScaleIn
  property_count: 0
  slug: ec2-auto-scaling-disable-scale-in
- name: EbsOptimized
  property_count: 0
  slug: ec2-auto-scaling-ebs-optimized
- name: Ebs
  property_count: 7
  slug: ec2-auto-scaling-ebs
- name: EnableMetricsCollectionQuery
  property_count: 3
  slug: ec2-auto-scaling-enable-metrics-collection-query
- name: EnabledMetric
  property_count: 2
  slug: ec2-auto-scaling-enabled-metric
- name: EnabledMetrics
  property_count: 0
  slug: ec2-auto-scaling-enabled-metrics
- name: EnterStandbyAnswer
  property_count: 1
  slug: ec2-auto-scaling-enter-standby-answer
- name: EnterStandbyQuery
  property_count: 3
  slug: ec2-auto-scaling-enter-standby-query
- name: EstimatedInstanceWarmup
  property_count: 0
  slug: ec2-auto-scaling-estimated-instance-warmup
- name: ExcludedInstance
  property_count: 0
  slug: ec2-auto-scaling-excluded-instance
- name: ExcludedInstanceTypes
  property_count: 0
  slug: ec2-auto-scaling-excluded-instance-types
- name: ExecutePolicyType
  property_count: 5
  slug: ec2-auto-scaling-execute-policy-type
- name: ExitStandbyAnswer
  property_count: 1
  slug: ec2-auto-scaling-exit-standby-answer
- name: ExitStandbyQuery
  property_count: 2
  slug: ec2-auto-scaling-exit-standby-query
- name: FailedScheduledUpdateGroupActionRequest
  property_count: 3
  slug: ec2-auto-scaling-failed-scheduled-update-group-action-request
- name: FailedScheduledUpdateGroupActionRequests
  property_count: 0
  slug: ec2-auto-scaling-failed-scheduled-update-group-action-requests
- name: Filter
  property_count: 2
  slug: ec2-auto-scaling-filter
- name: Filters
  property_count: 0
  slug: ec2-auto-scaling-filters
- name: ForceDelete
  property_count: 0
  slug: ec2-auto-scaling-force-delete
- name: GetPredictiveScalingForecastAnswer
  property_count: 3
  slug: ec2-auto-scaling-get-predictive-scaling-forecast-answer
- name: GetPredictiveScalingForecastType
  property_count: 4
  slug: ec2-auto-scaling-get-predictive-scaling-forecast-type
- name: GlobalTimeout
  property_count: 0
  slug: ec2-auto-scaling-global-timeout
- name: HealthCheckGracePeriod
  property_count: 0
  slug: ec2-auto-scaling-health-check-grace-period
- name: HeartbeatTimeout
  property_count: 0
  slug: ec2-auto-scaling-heartbeat-timeout
- name: HonorCooldown
  property_count: 0
  slug: ec2-auto-scaling-honor-cooldown
- name: IncludeDeletedGroups
  property_count: 0
  slug: ec2-auto-scaling-include-deleted-groups
- name: InstanceGeneration
  property_count: 0
  slug: ec2-auto-scaling-instance-generation
- name: InstanceGenerations
  property_count: 0
  slug: ec2-auto-scaling-instance-generations
- name: InstanceIds
  property_count: 0
  slug: ec2-auto-scaling-instance-ids
- name: InstanceMetadataEndpointState
  property_count: 0
  slug: ec2-auto-scaling-instance-metadata-endpoint-state
- name: InstanceMetadataHttpPutResponseHopLimit
  property_count: 0
  slug: ec2-auto-scaling-instance-metadata-http-put-response-hop-limit
- name: InstanceMetadataHttpTokensState
  property_count: 0
  slug: ec2-auto-scaling-instance-metadata-http-tokens-state
- name: InstanceMetadataOptions
  property_count: 3
  slug: ec2-auto-scaling-instance-metadata-options
- name: InstanceMonitoring
  property_count: 1
  slug: ec2-auto-scaling-instance-monitoring
- name: InstanceProtected
  property_count: 0
  slug: ec2-auto-scaling-instance-protected
- name: InstanceRefreshIds
  property_count: 0
  slug: ec2-auto-scaling-instance-refresh-ids
- name: InstanceRefreshInProgressFault
  property_count: 0
  slug: ec2-auto-scaling-instance-refresh-in-progress-fault
- name: InstanceRefreshLivePoolProgress
  property_count: 2
  slug: ec2-auto-scaling-instance-refresh-live-pool-progress
- name: InstanceRefreshProgressDetails
  property_count: 2
  slug: ec2-auto-scaling-instance-refresh-progress-details
- name: InstanceRefresh
  property_count: 12
  slug: ec2-auto-scaling-instance-refresh
- name: InstanceRefreshStatus
  property_count: 0
  slug: ec2-auto-scaling-instance-refresh-status
- name: InstanceRefreshWarmPoolProgress
  property_count: 2
  slug: ec2-auto-scaling-instance-refresh-warm-pool-progress
- name: InstanceRefreshes
  property_count: 0
  slug: ec2-auto-scaling-instance-refreshes
- name: InstanceRequirements
  property_count: 23
  slug: ec2-auto-scaling-instance-requirements
- name: InstanceReusePolicy
  property_count: 1
  slug: ec2-auto-scaling-instance-reuse-policy
- name: Instance
  property_count: 9
  slug: ec2-auto-scaling-instance
- name: InstancesDistribution
  property_count: 6
  slug: ec2-auto-scaling-instances-distribution
- name: Instances
  property_count: 0
  slug: ec2-auto-scaling-instances
- name: InstancesToUpdate
  property_count: 0
  slug: ec2-auto-scaling-instances-to-update
- name: IntPercent
  property_count: 0
  slug: ec2-auto-scaling-int-percent
- name: InvalidNextToken
  property_count: 0
  slug: ec2-auto-scaling-invalid-next-token
- name: IrreversibleInstanceRefreshFault
  property_count: 0
  slug: ec2-auto-scaling-irreversible-instance-refresh-fault
- name: LaunchConfigurationNameType
  property_count: 1
  slug: ec2-auto-scaling-launch-configuration-name-type
- name: LaunchConfigurationNames
  property_count: 0
  slug: ec2-auto-scaling-launch-configuration-names
- name: LaunchConfigurationNamesType
  property_count: 3
  slug: ec2-auto-scaling-launch-configuration-names-type
- name: LaunchConfiguration
  property_count: 20
  slug: ec2-auto-scaling-launch-configuration
- name: LaunchConfigurations
  property_count: 0
  slug: ec2-auto-scaling-launch-configurations
- name: LaunchConfigurationsType
  property_count: 2
  slug: ec2-auto-scaling-launch-configurations-type
- name: LaunchTemplateName
  property_count: 0
  slug: ec2-auto-scaling-launch-template-name
- name: LaunchTemplateOverrides
  property_count: 4
  slug: ec2-auto-scaling-launch-template-overrides
- name: LaunchTemplate
  property_count: 2
  slug: ec2-auto-scaling-launch-template
- name: LaunchTemplateSpecification
  property_count: 3
  slug: ec2-auto-scaling-launch-template-specification
- name: LifecycleActionResult
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-action-result
- name: LifecycleActionToken
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-action-token
- name: LifecycleHookNames
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-hook-names
- name: LifecycleHook
  property_count: 9
  slug: ec2-auto-scaling-lifecycle-hook
- name: LifecycleHookSpecification
  property_count: 7
  slug: ec2-auto-scaling-lifecycle-hook-specification
- name: LifecycleHookSpecifications
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-hook-specifications
- name: LifecycleHooks
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-hooks
- name: LifecycleState
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-state
- name: LifecycleTransition
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-transition
- name: LimitExceededFault
  property_count: 0
  slug: ec2-auto-scaling-limit-exceeded-fault
- name: LoadBalancerNames
  property_count: 0
  slug: ec2-auto-scaling-load-balancer-names
- name: LoadBalancerState
  property_count: 2
  slug: ec2-auto-scaling-load-balancer-state
- name: LoadBalancerStates
  property_count: 0
  slug: ec2-auto-scaling-load-balancer-states
- name: LoadBalancerTargetGroupState
  property_count: 2
  slug: ec2-auto-scaling-load-balancer-target-group-state
- name: LoadBalancerTargetGroupStates
  property_count: 0
  slug: ec2-auto-scaling-load-balancer-target-group-states
- name: LoadForecast
  property_count: 3
  slug: ec2-auto-scaling-load-forecast
- name: LoadForecasts
  property_count: 0
  slug: ec2-auto-scaling-load-forecasts
- name: LocalStorage
  property_count: 0
  slug: ec2-auto-scaling-local-storage
- name: LocalStorageType
  property_count: 0
  slug: ec2-auto-scaling-local-storage-type
- name: LocalStorageTypes
  property_count: 0
  slug: ec2-auto-scaling-local-storage-types
- name: MaxGroupPreparedCapacity
  property_count: 0
  slug: ec2-auto-scaling-max-group-prepared-capacity
- name: MaxInstanceLifetime
  property_count: 0
  slug: ec2-auto-scaling-max-instance-lifetime
- name: MaxNumberOfAutoScalingGroups
  property_count: 0
  slug: ec2-auto-scaling-max-number-of-auto-scaling-groups
- name: MaxNumberOfLaunchConfigurations
  property_count: 0
  slug: ec2-auto-scaling-max-number-of-launch-configurations
- name: MaxRecords
  property_count: 0
  slug: ec2-auto-scaling-max-records
- name: MemoryGiBPerVCpuRequest
  property_count: 2
  slug: ec2-auto-scaling-memory-gi-b-per-v-cpu-request
- name: MemoryMiBRequest
  property_count: 2
  slug: ec2-auto-scaling-memory-mi-b-request
- name: MetricCollectionType
  property_count: 1
  slug: ec2-auto-scaling-metric-collection-type
- name: MetricCollectionTypes
  property_count: 0
  slug: ec2-auto-scaling-metric-collection-types
- name: MetricDataQueries
  property_count: 0
  slug: ec2-auto-scaling-metric-data-queries
- name: MetricDataQuery
  property_count: 5
  slug: ec2-auto-scaling-metric-data-query
- name: MetricDimensionName
  property_count: 0
  slug: ec2-auto-scaling-metric-dimension-name
- name: MetricDimension
  property_count: 2
  slug: ec2-auto-scaling-metric-dimension
- name: MetricDimensionValue
  property_count: 0
  slug: ec2-auto-scaling-metric-dimension-value
- name: MetricDimensions
  property_count: 0
  slug: ec2-auto-scaling-metric-dimensions
- name: MetricGranularityType
  property_count: 1
  slug: ec2-auto-scaling-metric-granularity-type
- name: MetricGranularityTypes
  property_count: 0
  slug: ec2-auto-scaling-metric-granularity-types
- name: MetricName
  property_count: 0
  slug: ec2-auto-scaling-metric-name
- name: MetricNamespace
  property_count: 0
  slug: ec2-auto-scaling-metric-namespace
- name: MetricScale
  property_count: 0
  slug: ec2-auto-scaling-metric-scale
- name: Metric
  property_count: 3
  slug: ec2-auto-scaling-metric
- name: MetricStat
  property_count: 3
  slug: ec2-auto-scaling-metric-stat
- name: MetricStatistic
  property_count: 0
  slug: ec2-auto-scaling-metric-statistic
- name: MetricType
  property_count: 0
  slug: ec2-auto-scaling-metric-type
- name: MetricUnit
  property_count: 0
  slug: ec2-auto-scaling-metric-unit
- name: Metrics
  property_count: 0
  slug: ec2-auto-scaling-metrics
- name: MinAdjustmentMagnitude
  property_count: 0
  slug: ec2-auto-scaling-min-adjustment-magnitude
- name: MinAdjustmentStep
  property_count: 0
  slug: ec2-auto-scaling-min-adjustment-step
- name: MixedInstanceSpotPrice
  property_count: 0
  slug: ec2-auto-scaling-mixed-instance-spot-price
- name: MixedInstancesPolicy
  property_count: 2
  slug: ec2-auto-scaling-mixed-instances-policy
- name: MonitoringEnabled
  property_count: 0
  slug: ec2-auto-scaling-monitoring-enabled
- name: NetworkBandwidthGbpsRequest
  property_count: 2
  slug: ec2-auto-scaling-network-bandwidth-gbps-request
- name: NetworkInterfaceCountRequest
  property_count: 2
  slug: ec2-auto-scaling-network-interface-count-request
- name: NoDevice
  property_count: 0
  slug: ec2-auto-scaling-no-device
- name: NonZeroIntPercent
  property_count: 0
  slug: ec2-auto-scaling-non-zero-int-percent
- name: NotificationConfiguration
  property_count: 3
  slug: ec2-auto-scaling-notification-configuration
- name: NotificationConfigurations
  property_count: 0
  slug: ec2-auto-scaling-notification-configurations
- name: NotificationTargetResourceName
  property_count: 0
  slug: ec2-auto-scaling-notification-target-resource-name
- name: NullableBoolean
  property_count: 0
  slug: ec2-auto-scaling-nullable-boolean
- name: NullablePositiveDouble
  property_count: 0
  slug: ec2-auto-scaling-nullable-positive-double
- name: NullablePositiveInteger
  property_count: 0
  slug: ec2-auto-scaling-nullable-positive-integer
- name: NumberOfAutoScalingGroups
  property_count: 0
  slug: ec2-auto-scaling-number-of-auto-scaling-groups
- name: NumberOfLaunchConfigurations
  property_count: 0
  slug: ec2-auto-scaling-number-of-launch-configurations
- name: OnDemandBaseCapacity
  property_count: 0
  slug: ec2-auto-scaling-on-demand-base-capacity
- name: OnDemandPercentageAboveBaseCapacity
  property_count: 0
  slug: ec2-auto-scaling-on-demand-percentage-above-base-capacity
- name: Overrides
  property_count: 0
  slug: ec2-auto-scaling-overrides
- name: PoliciesType
  property_count: 2
  slug: ec2-auto-scaling-policies-type
- name: PolicyARNType
  property_count: 2
  slug: ec2-auto-scaling-policy-arn-type
- name: PolicyIncrement
  property_count: 0
  slug: ec2-auto-scaling-policy-increment
- name: PolicyNames
  property_count: 0
  slug: ec2-auto-scaling-policy-names
- name: PolicyTypes
  property_count: 0
  slug: ec2-auto-scaling-policy-types
- name: PredefinedLoadMetricType
  property_count: 0
  slug: ec2-auto-scaling-predefined-load-metric-type
- name: PredefinedMetricPairType
  property_count: 0
  slug: ec2-auto-scaling-predefined-metric-pair-type
- name: PredefinedMetricSpecification
  property_count: 2
  slug: ec2-auto-scaling-predefined-metric-specification
- name: PredefinedScalingMetricType
  property_count: 0
  slug: ec2-auto-scaling-predefined-scaling-metric-type
- name: PredictiveScalingConfiguration
  property_count: 5
  slug: ec2-auto-scaling-predictive-scaling-configuration
- name: PredictiveScalingCustomizedCapacityMetric
  property_count: 1
  slug: ec2-auto-scaling-predictive-scaling-customized-capacity-metric
- name: PredictiveScalingCustomizedLoadMetric
  property_count: 1
  slug: ec2-auto-scaling-predictive-scaling-customized-load-metric
- name: PredictiveScalingCustomizedScalingMetric
  property_count: 1
  slug: ec2-auto-scaling-predictive-scaling-customized-scaling-metric
- name: PredictiveScalingForecastTimestamps
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-forecast-timestamps
- name: PredictiveScalingForecastValues
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-forecast-values
- name: PredictiveScalingMaxCapacityBreachBehavior
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-max-capacity-breach-behavior
- name: PredictiveScalingMaxCapacityBuffer
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-max-capacity-buffer
- name: PredictiveScalingMetricSpecification
  property_count: 7
  slug: ec2-auto-scaling-predictive-scaling-metric-specification
- name: PredictiveScalingMetricSpecifications
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-metric-specifications
- name: PredictiveScalingMode
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-mode
- name: PredictiveScalingPredefinedLoadMetric
  property_count: 2
  slug: ec2-auto-scaling-predictive-scaling-predefined-load-metric
- name: PredictiveScalingPredefinedMetricPair
  property_count: 2
  slug: ec2-auto-scaling-predictive-scaling-predefined-metric-pair
- name: PredictiveScalingPredefinedScalingMetric
  property_count: 2
  slug: ec2-auto-scaling-predictive-scaling-predefined-scaling-metric
- name: PredictiveScalingSchedulingBufferTime
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-scheduling-buffer-time
- name: ProcessNames
  property_count: 0
  slug: ec2-auto-scaling-process-names
- name: ProcessType
  property_count: 1
  slug: ec2-auto-scaling-process-type
- name: Processes
  property_count: 0
  slug: ec2-auto-scaling-processes
- name: ProcessesType
  property_count: 1
  slug: ec2-auto-scaling-processes-type
- name: Progress
  property_count: 0
  slug: ec2-auto-scaling-progress
- name: PropagateAtLaunch
  property_count: 0
  slug: ec2-auto-scaling-propagate-at-launch
- name: ProtectedFromScaleIn
  property_count: 0
  slug: ec2-auto-scaling-protected-from-scale-in
- name: PutLifecycleHookAnswer
  property_count: 0
  slug: ec2-auto-scaling-put-lifecycle-hook-answer
- name: PutLifecycleHookType
  property_count: 8
  slug: ec2-auto-scaling-put-lifecycle-hook-type
- name: PutNotificationConfigurationType
  property_count: 3
  slug: ec2-auto-scaling-put-notification-configuration-type
- name: PutScalingPolicyType
  property_count: 14
  slug: ec2-auto-scaling-put-scaling-policy-type
- name: PutScheduledUpdateGroupActionType
  property_count: 10
  slug: ec2-auto-scaling-put-scheduled-update-group-action-type
- name: PutWarmPoolAnswer
  property_count: 0
  slug: ec2-auto-scaling-put-warm-pool-answer
- name: PutWarmPoolType
  property_count: 5
  slug: ec2-auto-scaling-put-warm-pool-type
- name: RecordLifecycleActionHeartbeatAnswer
  property_count: 0
  slug: ec2-auto-scaling-record-lifecycle-action-heartbeat-answer
- name: RecordLifecycleActionHeartbeatType
  property_count: 4
  slug: ec2-auto-scaling-record-lifecycle-action-heartbeat-type
- name: RefreshInstanceWarmup
  property_count: 0
  slug: ec2-auto-scaling-refresh-instance-warmup
- name: RefreshPreferences
  property_count: 8
  slug: ec2-auto-scaling-refresh-preferences
- name: RefreshStrategy
  property_count: 0
  slug: ec2-auto-scaling-refresh-strategy
- name: ResourceContentionFault
  property_count: 0
  slug: ec2-auto-scaling-resource-contention-fault
- name: ResourceInUseFault
  property_count: 0
  slug: ec2-auto-scaling-resource-in-use-fault
- name: ResourceName
  property_count: 0
  slug: ec2-auto-scaling-resource-name
- name: ReturnData
  property_count: 0
  slug: ec2-auto-scaling-return-data
- name: ReuseOnScaleIn
  property_count: 0
  slug: ec2-auto-scaling-reuse-on-scale-in
- name: RollbackDetails
  property_count: 5
  slug: ec2-auto-scaling-rollback-details
- name: RollbackInstanceRefreshAnswer
  property_count: 1
  slug: ec2-auto-scaling-rollback-instance-refresh-answer
- name: RollbackInstanceRefreshType
  property_count: 1
  slug: ec2-auto-scaling-rollback-instance-refresh-type
- name: ScaleInProtectedInstances
  property_count: 0
  slug: ec2-auto-scaling-scale-in-protected-instances
- name: ScalingActivityInProgressFault
  property_count: 0
  slug: ec2-auto-scaling-scaling-activity-in-progress-fault
- name: ScalingActivityStatusCode
  property_count: 0
  slug: ec2-auto-scaling-scaling-activity-status-code
- name: ScalingPolicies
  property_count: 0
  slug: ec2-auto-scaling-scaling-policies
- name: ScalingPolicyEnabled
  property_count: 0
  slug: ec2-auto-scaling-scaling-policy-enabled
- name: ScalingPolicy
  property_count: 16
  slug: ec2-auto-scaling-scaling-policy
- name: ScalingProcessQuery
  property_count: 2
  slug: ec2-auto-scaling-scaling-process-query
- name: ScheduledActionNames
  property_count: 0
  slug: ec2-auto-scaling-scheduled-action-names
- name: ScheduledActionsType
  property_count: 2
  slug: ec2-auto-scaling-scheduled-actions-type
- name: ScheduledUpdateGroupActionRequest
  property_count: 8
  slug: ec2-auto-scaling-scheduled-update-group-action-request
- name: ScheduledUpdateGroupActionRequests
  property_count: 0
  slug: ec2-auto-scaling-scheduled-update-group-action-requests
- name: ScheduledUpdateGroupAction
  property_count: 11
  slug: ec2-auto-scaling-scheduled-update-group-action
- name: ScheduledUpdateGroupActions
  property_count: 0
  slug: ec2-auto-scaling-scheduled-update-group-actions
- name: SecurityGroups
  property_count: 0
  slug: ec2-auto-scaling-security-groups
- name: ServiceLinkedRoleFailure
  property_count: 0
  slug: ec2-auto-scaling-service-linked-role-failure
- name: SetDesiredCapacityType
  property_count: 3
  slug: ec2-auto-scaling-set-desired-capacity-type
- name: SetInstanceHealthQuery
  property_count: 3
  slug: ec2-auto-scaling-set-instance-health-query
- name: SetInstanceProtectionAnswer
  property_count: 0
  slug: ec2-auto-scaling-set-instance-protection-answer
- name: SetInstanceProtectionQuery
  property_count: 3
  slug: ec2-auto-scaling-set-instance-protection-query
- name: ShouldDecrementDesiredCapacity
  property_count: 0
  slug: ec2-auto-scaling-should-decrement-desired-capacity
- name: ShouldRespectGracePeriod
  property_count: 0
  slug: ec2-auto-scaling-should-respect-grace-period
- name: SkipMatching
  property_count: 0
  slug: ec2-auto-scaling-skip-matching
- name: SpotInstancePools
  property_count: 0
  slug: ec2-auto-scaling-spot-instance-pools
- name: SpotPrice
  property_count: 0
  slug: ec2-auto-scaling-spot-price
- name: StandbyInstances
  property_count: 0
  slug: ec2-auto-scaling-standby-instances
- name: StartInstanceRefreshAnswer
  property_count: 1
  slug: ec2-auto-scaling-start-instance-refresh-answer
- name: StartInstanceRefreshType
  property_count: 4
  slug: ec2-auto-scaling-start-instance-refresh-type
- name: StepAdjustment
  property_count: 3
  slug: ec2-auto-scaling-step-adjustment
- name: StepAdjustments
  property_count: 0
  slug: ec2-auto-scaling-step-adjustments
- name: SuspendedProcess
  property_count: 2
  slug: ec2-auto-scaling-suspended-process
- name: SuspendedProcesses
  property_count: 0
  slug: ec2-auto-scaling-suspended-processes
- name: TagDescriptionList
  property_count: 0
  slug: ec2-auto-scaling-tag-description-list
- name: TagDescription
  property_count: 5
  slug: ec2-auto-scaling-tag-description
- name: TagKey
  property_count: 0
  slug: ec2-auto-scaling-tag-key
- name: Tag
  property_count: 5
  slug: ec2-auto-scaling-tag
- name: TagValue
  property_count: 0
  slug: ec2-auto-scaling-tag-value
- name: Tags
  property_count: 0
  slug: ec2-auto-scaling-tags
- name: TagsType
  property_count: 2
  slug: ec2-auto-scaling-tags-type
- name: TargetGroupARNs
  property_count: 0
  slug: ec2-auto-scaling-target-group-ar-ns
- name: TargetTrackingConfiguration
  property_count: 4
  slug: ec2-auto-scaling-target-tracking-configuration
- name: TargetTrackingMetricDataQueries
  property_count: 0
  slug: ec2-auto-scaling-target-tracking-metric-data-queries
- name: TargetTrackingMetricDataQuery
  property_count: 5
  slug: ec2-auto-scaling-target-tracking-metric-data-query
- name: TargetTrackingMetricStat
  property_count: 3
  slug: ec2-auto-scaling-target-tracking-metric-stat
- name: TerminateInstanceInAutoScalingGroupType
  property_count: 2
  slug: ec2-auto-scaling-terminate-instance-in-auto-scaling-group-type
- name: TerminationPolicies
  property_count: 0
  slug: ec2-auto-scaling-termination-policies
- name: TimestampType
  property_count: 0
  slug: ec2-auto-scaling-timestamp-type
- name: TotalLocalStorageGBRequest
  property_count: 2
  slug: ec2-auto-scaling-total-local-storage-gb-request
- name: TrafficSourceIdentifier
  property_count: 2
  slug: ec2-auto-scaling-traffic-source-identifier
- name: TrafficSourceState
  property_count: 4
  slug: ec2-auto-scaling-traffic-source-state
- name: TrafficSourceStates
  property_count: 0
  slug: ec2-auto-scaling-traffic-source-states
- name: TrafficSources
  property_count: 0
  slug: ec2-auto-scaling-traffic-sources
- name: UpdateAutoScalingGroupType
  property_count: 21
  slug: ec2-auto-scaling-update-auto-scaling-group-type
- name: VCpuCountRequest
  property_count: 2
  slug: ec2-auto-scaling-v-cpu-count-request
- name: Values
  property_count: 0
  slug: ec2-auto-scaling-values
- name: WarmPoolConfiguration
  property_count: 5
  slug: ec2-auto-scaling-warm-pool-configuration
- name: WarmPoolMinSize
  property_count: 0
  slug: ec2-auto-scaling-warm-pool-min-size
- name: WarmPoolSize
  property_count: 0
  slug: ec2-auto-scaling-warm-pool-size
- name: WarmPoolState
  property_count: 0
  slug: ec2-auto-scaling-warm-pool-state
- name: WarmPoolStatus
  property_count: 0
  slug: ec2-auto-scaling-warm-pool-status
- name: XmlStringMaxLen1023
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len1023
- name: XmlStringMaxLen1600
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len1600
- name: XmlStringMaxLen19
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len19
- name: XmlStringMaxLen2047
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len2047
- name: XmlStringMaxLen255
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len255
- name: XmlStringMaxLen32
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len32
- name: XmlStringMaxLen511
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len511
- name: XmlStringMaxLen64
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len64
- name: XmlStringMetricLabel
  property_count: 0
  slug: ec2-auto-scaling-xml-string-metric-label
- name: XmlStringMetricStat
  property_count: 0
  slug: ec2-auto-scaling-xml-string-metric-stat
- name: XmlString
  property_count: 0
  slug: ec2-auto-scaling-xml-string
- name: XmlStringUserData
  property_count: 0
  slug: ec2-auto-scaling-xml-string-user-data
json_structures:
- name: Ec2 Auto Scaling Accelerator Count Request Structure
  property_count: 2
  slug: ec2-auto-scaling-accelerator-count-request-structure
- name: Ec2 Auto Scaling Accelerator Manufacturer Structure
  property_count: 0
  slug: ec2-auto-scaling-accelerator-manufacturer-structure
- name: Ec2 Auto Scaling Accelerator Manufacturers Structure
  property_count: 0
  slug: ec2-auto-scaling-accelerator-manufacturers-structure
- name: Ec2 Auto Scaling Accelerator Name Structure
  property_count: 0
  slug: ec2-auto-scaling-accelerator-name-structure
- name: Ec2 Auto Scaling Accelerator Names Structure
  property_count: 0
  slug: ec2-auto-scaling-accelerator-names-structure
- name: Ec2 Auto Scaling Accelerator Total Memory Mi B Request Structure
  property_count: 2
  slug: ec2-auto-scaling-accelerator-total-memory-mi-b-request-structure
- name: Ec2 Auto Scaling Accelerator Type Structure
  property_count: 0
  slug: ec2-auto-scaling-accelerator-type-structure
- name: Ec2 Auto Scaling Accelerator Types Structure
  property_count: 0
  slug: ec2-auto-scaling-accelerator-types-structure
- name: Ec2 Auto Scaling Active Instance Refresh Not Found Fault Structure
  property_count: 0
  slug: ec2-auto-scaling-active-instance-refresh-not-found-fault-structure
- name: Ec2 Auto Scaling Activities Structure
  property_count: 0
  slug: ec2-auto-scaling-activities-structure
- name: Ec2 Auto Scaling Activities Type Structure
  property_count: 2
  slug: ec2-auto-scaling-activities-type-structure
- name: Ec2 Auto Scaling Activity Ids Structure
  property_count: 0
  slug: ec2-auto-scaling-activity-ids-structure
- name: Ec2 Auto Scaling Activity Structure
  property_count: 12
  slug: ec2-auto-scaling-activity-structure
- name: Ec2 Auto Scaling Activity Type Structure
  property_count: 1
  slug: ec2-auto-scaling-activity-type-structure
- name: Ec2 Auto Scaling Adjustment Type Structure
  property_count: 1
  slug: ec2-auto-scaling-adjustment-type-structure
- name: Ec2 Auto Scaling Adjustment Types Structure
  property_count: 0
  slug: ec2-auto-scaling-adjustment-types-structure
- name: Ec2 Auto Scaling Alarm Structure
  property_count: 2
  slug: ec2-auto-scaling-alarm-structure
- name: Ec2 Auto Scaling Alarms Structure
  property_count: 0
  slug: ec2-auto-scaling-alarms-structure
- name: Ec2 Auto Scaling Allowed Instance Type Structure
  property_count: 0
  slug: ec2-auto-scaling-allowed-instance-type-structure
- name: Ec2 Auto Scaling Allowed Instance Types Structure
  property_count: 0
  slug: ec2-auto-scaling-allowed-instance-types-structure
- name: Ec2 Auto Scaling Already Exists Fault Structure
  property_count: 0
  slug: ec2-auto-scaling-already-exists-fault-structure
- name: Ec2 Auto Scaling Ascii String Max Len255 Structure
  property_count: 0
  slug: ec2-auto-scaling-ascii-string-max-len255-structure
- name: Ec2 Auto Scaling Associate Public Ip Address Structure
  property_count: 0
  slug: ec2-auto-scaling-associate-public-ip-address-structure
- name: Ec2 Auto Scaling Attach Instances Query Structure
  property_count: 2
  slug: ec2-auto-scaling-attach-instances-query-structure
- name: Ec2 Auto Scaling Attach Load Balancer Target Groups Result Type Structure
  property_count: 0
  slug: ec2-auto-scaling-attach-load-balancer-target-groups-result-type-structure
- name: Ec2 Auto Scaling Attach Load Balancer Target Groups Type Structure
  property_count: 2
  slug: ec2-auto-scaling-attach-load-balancer-target-groups-type-structure
- name: Ec2 Auto Scaling Attach Load Balancers Result Type Structure
  property_count: 0
  slug: ec2-auto-scaling-attach-load-balancers-result-type-structure
- name: Ec2 Auto Scaling Attach Load Balancers Type Structure
  property_count: 2
  slug: ec2-auto-scaling-attach-load-balancers-type-structure
- name: Ec2 Auto Scaling Attach Traffic Sources Result Type Structure
  property_count: 0
  slug: ec2-auto-scaling-attach-traffic-sources-result-type-structure
- name: Ec2 Auto Scaling Attach Traffic Sources Type Structure
  property_count: 2
  slug: ec2-auto-scaling-attach-traffic-sources-type-structure
- name: Ec2 Auto Scaling Auto Rollback Structure
  property_count: 0
  slug: ec2-auto-scaling-auto-rollback-structure
- name: Ec2 Auto Scaling Auto Scaling Group Desired Capacity Structure
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-group-desired-capacity-structure
- name: Ec2 Auto Scaling Auto Scaling Group Max Size Structure
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-group-max-size-structure
- name: Ec2 Auto Scaling Auto Scaling Group Min Size Structure
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-group-min-size-structure
- name: Ec2 Auto Scaling Auto Scaling Group Names Structure
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-group-names-structure
- name: Ec2 Auto Scaling Auto Scaling Group Names Type Structure
  property_count: 4
  slug: ec2-auto-scaling-auto-scaling-group-names-type-structure
- name: Ec2 Auto Scaling Auto Scaling Group Predicted Capacity Structure
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-group-predicted-capacity-structure
- name: Ec2 Auto Scaling Auto Scaling Group State Structure
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-group-state-structure
- name: Ec2 Auto Scaling Auto Scaling Group Structure
  property_count: 34
  slug: ec2-auto-scaling-auto-scaling-group-structure
- name: Ec2 Auto Scaling Auto Scaling Groups Structure
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-groups-structure
- name: Ec2 Auto Scaling Auto Scaling Groups Type Structure
  property_count: 2
  slug: ec2-auto-scaling-auto-scaling-groups-type-structure
- name: Ec2 Auto Scaling Auto Scaling Instance Details Structure
  property_count: 10
  slug: ec2-auto-scaling-auto-scaling-instance-details-structure
- name: Ec2 Auto Scaling Auto Scaling Instances Structure
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-instances-structure
- name: Ec2 Auto Scaling Auto Scaling Instances Type Structure
  property_count: 2
  slug: ec2-auto-scaling-auto-scaling-instances-type-structure
- name: Ec2 Auto Scaling Auto Scaling Notification Types Structure
  property_count: 0
  slug: ec2-auto-scaling-auto-scaling-notification-types-structure
- name: Ec2 Auto Scaling Availability Zones Structure
  property_count: 0
  slug: ec2-auto-scaling-availability-zones-structure
- name: Ec2 Auto Scaling Bare Metal Structure
  property_count: 0
  slug: ec2-auto-scaling-bare-metal-structure
- name: Ec2 Auto Scaling Baseline Ebs Bandwidth Mbps Request Structure
  property_count: 2
  slug: ec2-auto-scaling-baseline-ebs-bandwidth-mbps-request-structure
- name: Ec2 Auto Scaling Batch Delete Scheduled Action Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-batch-delete-scheduled-action-answer-structure
- name: Ec2 Auto Scaling Batch Delete Scheduled Action Type Structure
  property_count: 2
  slug: ec2-auto-scaling-batch-delete-scheduled-action-type-structure
- name: Ec2 Auto Scaling Batch Put Scheduled Update Group Action Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-batch-put-scheduled-update-group-action-answer-structure
- name: Ec2 Auto Scaling Batch Put Scheduled Update Group Action Type Structure
  property_count: 2
  slug: ec2-auto-scaling-batch-put-scheduled-update-group-action-type-structure
- name: Ec2 Auto Scaling Block Device Ebs Delete On Termination Structure
  property_count: 0
  slug: ec2-auto-scaling-block-device-ebs-delete-on-termination-structure
- name: Ec2 Auto Scaling Block Device Ebs Encrypted Structure
  property_count: 0
  slug: ec2-auto-scaling-block-device-ebs-encrypted-structure
- name: Ec2 Auto Scaling Block Device Ebs Iops Structure
  property_count: 0
  slug: ec2-auto-scaling-block-device-ebs-iops-structure
- name: Ec2 Auto Scaling Block Device Ebs Throughput Structure
  property_count: 0
  slug: ec2-auto-scaling-block-device-ebs-throughput-structure
- name: Ec2 Auto Scaling Block Device Ebs Volume Size Structure
  property_count: 0
  slug: ec2-auto-scaling-block-device-ebs-volume-size-structure
- name: Ec2 Auto Scaling Block Device Ebs Volume Type Structure
  property_count: 0
  slug: ec2-auto-scaling-block-device-ebs-volume-type-structure
- name: Ec2 Auto Scaling Block Device Mapping Structure
  property_count: 4
  slug: ec2-auto-scaling-block-device-mapping-structure
- name: Ec2 Auto Scaling Block Device Mappings Structure
  property_count: 0
  slug: ec2-auto-scaling-block-device-mappings-structure
- name: Ec2 Auto Scaling Burstable Performance Structure
  property_count: 0
  slug: ec2-auto-scaling-burstable-performance-structure
- name: Ec2 Auto Scaling Cancel Instance Refresh Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-cancel-instance-refresh-answer-structure
- name: Ec2 Auto Scaling Cancel Instance Refresh Type Structure
  property_count: 1
  slug: ec2-auto-scaling-cancel-instance-refresh-type-structure
- name: Ec2 Auto Scaling Capacity Forecast Structure
  property_count: 2
  slug: ec2-auto-scaling-capacity-forecast-structure
- name: Ec2 Auto Scaling Capacity Rebalance Enabled Structure
  property_count: 0
  slug: ec2-auto-scaling-capacity-rebalance-enabled-structure
- name: Ec2 Auto Scaling Checkpoint Delay Structure
  property_count: 0
  slug: ec2-auto-scaling-checkpoint-delay-structure
- name: Ec2 Auto Scaling Checkpoint Percentages Structure
  property_count: 0
  slug: ec2-auto-scaling-checkpoint-percentages-structure
- name: Ec2 Auto Scaling Classic Link Vpc Security Groups Structure
  property_count: 0
  slug: ec2-auto-scaling-classic-link-vpc-security-groups-structure
- name: Ec2 Auto Scaling Complete Lifecycle Action Answer Structure
  property_count: 0
  slug: ec2-auto-scaling-complete-lifecycle-action-answer-structure
- name: Ec2 Auto Scaling Complete Lifecycle Action Type Structure
  property_count: 5
  slug: ec2-auto-scaling-complete-lifecycle-action-type-structure
- name: Ec2 Auto Scaling Context Structure
  property_count: 0
  slug: ec2-auto-scaling-context-structure
- name: Ec2 Auto Scaling Cooldown Structure
  property_count: 0
  slug: ec2-auto-scaling-cooldown-structure
- name: Ec2 Auto Scaling Cpu Manufacturer Structure
  property_count: 0
  slug: ec2-auto-scaling-cpu-manufacturer-structure
- name: Ec2 Auto Scaling Cpu Manufacturers Structure
  property_count: 0
  slug: ec2-auto-scaling-cpu-manufacturers-structure
- name: Ec2 Auto Scaling Create Auto Scaling Group Type Structure
  property_count: 27
  slug: ec2-auto-scaling-create-auto-scaling-group-type-structure
- name: Ec2 Auto Scaling Create Launch Configuration Type Structure
  property_count: 19
  slug: ec2-auto-scaling-create-launch-configuration-type-structure
- name: Ec2 Auto Scaling Create Or Update Tags Type Structure
  property_count: 1
  slug: ec2-auto-scaling-create-or-update-tags-type-structure
- name: Ec2 Auto Scaling Customized Metric Specification Structure
  property_count: 6
  slug: ec2-auto-scaling-customized-metric-specification-structure
- name: Ec2 Auto Scaling Default Instance Warmup Structure
  property_count: 0
  slug: ec2-auto-scaling-default-instance-warmup-structure
- name: Ec2 Auto Scaling Delete Auto Scaling Group Type Structure
  property_count: 2
  slug: ec2-auto-scaling-delete-auto-scaling-group-type-structure
- name: Ec2 Auto Scaling Delete Lifecycle Hook Answer Structure
  property_count: 0
  slug: ec2-auto-scaling-delete-lifecycle-hook-answer-structure
- name: Ec2 Auto Scaling Delete Lifecycle Hook Type Structure
  property_count: 2
  slug: ec2-auto-scaling-delete-lifecycle-hook-type-structure
- name: Ec2 Auto Scaling Delete Notification Configuration Type Structure
  property_count: 2
  slug: ec2-auto-scaling-delete-notification-configuration-type-structure
- name: Ec2 Auto Scaling Delete Policy Type Structure
  property_count: 2
  slug: ec2-auto-scaling-delete-policy-type-structure
- name: Ec2 Auto Scaling Delete Scheduled Action Type Structure
  property_count: 2
  slug: ec2-auto-scaling-delete-scheduled-action-type-structure
- name: Ec2 Auto Scaling Delete Tags Type Structure
  property_count: 1
  slug: ec2-auto-scaling-delete-tags-type-structure
- name: Ec2 Auto Scaling Delete Warm Pool Answer Structure
  property_count: 0
  slug: ec2-auto-scaling-delete-warm-pool-answer-structure
- name: Ec2 Auto Scaling Delete Warm Pool Type Structure
  property_count: 2
  slug: ec2-auto-scaling-delete-warm-pool-type-structure
- name: Ec2 Auto Scaling Describe Account Limits Answer Structure
  property_count: 4
  slug: ec2-auto-scaling-describe-account-limits-answer-structure
- name: Ec2 Auto Scaling Describe Adjustment Types Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-describe-adjustment-types-answer-structure
- name: Ec2 Auto Scaling Describe Auto Scaling Instances Type Structure
  property_count: 3
  slug: ec2-auto-scaling-describe-auto-scaling-instances-type-structure
- name: Ec2 Auto Scaling Describe Auto Scaling Notification Types Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-describe-auto-scaling-notification-types-answer-structure
- name: Ec2 Auto Scaling Describe Instance Refreshes Answer Structure
  property_count: 2
  slug: ec2-auto-scaling-describe-instance-refreshes-answer-structure
- name: Ec2 Auto Scaling Describe Instance Refreshes Type Structure
  property_count: 4
  slug: ec2-auto-scaling-describe-instance-refreshes-type-structure
- name: Ec2 Auto Scaling Describe Lifecycle Hook Types Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-describe-lifecycle-hook-types-answer-structure
- name: Ec2 Auto Scaling Describe Lifecycle Hooks Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-describe-lifecycle-hooks-answer-structure
- name: Ec2 Auto Scaling Describe Lifecycle Hooks Type Structure
  property_count: 2
  slug: ec2-auto-scaling-describe-lifecycle-hooks-type-structure
- name: Ec2 Auto Scaling Describe Load Balancer Target Groups Request Structure
  property_count: 3
  slug: ec2-auto-scaling-describe-load-balancer-target-groups-request-structure
- name: Ec2 Auto Scaling Describe Load Balancer Target Groups Response Structure
  property_count: 2
  slug: ec2-auto-scaling-describe-load-balancer-target-groups-response-structure
- name: Ec2 Auto Scaling Describe Load Balancers Request Structure
  property_count: 3
  slug: ec2-auto-scaling-describe-load-balancers-request-structure
- name: Ec2 Auto Scaling Describe Load Balancers Response Structure
  property_count: 2
  slug: ec2-auto-scaling-describe-load-balancers-response-structure
- name: Ec2 Auto Scaling Describe Metric Collection Types Answer Structure
  property_count: 2
  slug: ec2-auto-scaling-describe-metric-collection-types-answer-structure
- name: Ec2 Auto Scaling Describe Notification Configurations Answer Structure
  property_count: 2
  slug: ec2-auto-scaling-describe-notification-configurations-answer-structure
- name: Ec2 Auto Scaling Describe Notification Configurations Type Structure
  property_count: 3
  slug: ec2-auto-scaling-describe-notification-configurations-type-structure
- name: Ec2 Auto Scaling Describe Policies Type Structure
  property_count: 5
  slug: ec2-auto-scaling-describe-policies-type-structure
- name: Ec2 Auto Scaling Describe Scaling Activities Type Structure
  property_count: 5
  slug: ec2-auto-scaling-describe-scaling-activities-type-structure
- name: Ec2 Auto Scaling Describe Scheduled Actions Type Structure
  property_count: 6
  slug: ec2-auto-scaling-describe-scheduled-actions-type-structure
- name: Ec2 Auto Scaling Describe Tags Type Structure
  property_count: 3
  slug: ec2-auto-scaling-describe-tags-type-structure
- name: Ec2 Auto Scaling Describe Termination Policy Types Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-describe-termination-policy-types-answer-structure
- name: Ec2 Auto Scaling Describe Traffic Sources Request Structure
  property_count: 4
  slug: ec2-auto-scaling-describe-traffic-sources-request-structure
- name: Ec2 Auto Scaling Describe Traffic Sources Response Structure
  property_count: 2
  slug: ec2-auto-scaling-describe-traffic-sources-response-structure
- name: Ec2 Auto Scaling Describe Warm Pool Answer Structure
  property_count: 3
  slug: ec2-auto-scaling-describe-warm-pool-answer-structure
- name: Ec2 Auto Scaling Describe Warm Pool Type Structure
  property_count: 3
  slug: ec2-auto-scaling-describe-warm-pool-type-structure
- name: Ec2 Auto Scaling Desired Configuration Structure
  property_count: 2
  slug: ec2-auto-scaling-desired-configuration-structure
- name: Ec2 Auto Scaling Detach Instances Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-detach-instances-answer-structure
- name: Ec2 Auto Scaling Detach Instances Query Structure
  property_count: 3
  slug: ec2-auto-scaling-detach-instances-query-structure
- name: Ec2 Auto Scaling Detach Load Balancer Target Groups Result Type Structure
  property_count: 0
  slug: ec2-auto-scaling-detach-load-balancer-target-groups-result-type-structure
- name: Ec2 Auto Scaling Detach Load Balancer Target Groups Type Structure
  property_count: 2
  slug: ec2-auto-scaling-detach-load-balancer-target-groups-type-structure
- name: Ec2 Auto Scaling Detach Load Balancers Result Type Structure
  property_count: 0
  slug: ec2-auto-scaling-detach-load-balancers-result-type-structure
- name: Ec2 Auto Scaling Detach Load Balancers Type Structure
  property_count: 2
  slug: ec2-auto-scaling-detach-load-balancers-type-structure
- name: Ec2 Auto Scaling Detach Traffic Sources Result Type Structure
  property_count: 0
  slug: ec2-auto-scaling-detach-traffic-sources-result-type-structure
- name: Ec2 Auto Scaling Detach Traffic Sources Type Structure
  property_count: 2
  slug: ec2-auto-scaling-detach-traffic-sources-type-structure
- name: Ec2 Auto Scaling Disable Metrics Collection Query Structure
  property_count: 2
  slug: ec2-auto-scaling-disable-metrics-collection-query-structure
- name: Ec2 Auto Scaling Disable Scale In Structure
  property_count: 0
  slug: ec2-auto-scaling-disable-scale-in-structure
- name: Ec2 Auto Scaling Ebs Optimized Structure
  property_count: 0
  slug: ec2-auto-scaling-ebs-optimized-structure
- name: Ec2 Auto Scaling Ebs Structure
  property_count: 7
  slug: ec2-auto-scaling-ebs-structure
- name: Ec2 Auto Scaling Enable Metrics Collection Query Structure
  property_count: 3
  slug: ec2-auto-scaling-enable-metrics-collection-query-structure
- name: Ec2 Auto Scaling Enabled Metric Structure
  property_count: 2
  slug: ec2-auto-scaling-enabled-metric-structure
- name: Ec2 Auto Scaling Enabled Metrics Structure
  property_count: 0
  slug: ec2-auto-scaling-enabled-metrics-structure
- name: Ec2 Auto Scaling Enter Standby Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-enter-standby-answer-structure
- name: Ec2 Auto Scaling Enter Standby Query Structure
  property_count: 3
  slug: ec2-auto-scaling-enter-standby-query-structure
- name: Ec2 Auto Scaling Estimated Instance Warmup Structure
  property_count: 0
  slug: ec2-auto-scaling-estimated-instance-warmup-structure
- name: Ec2 Auto Scaling Excluded Instance Structure
  property_count: 0
  slug: ec2-auto-scaling-excluded-instance-structure
- name: Ec2 Auto Scaling Excluded Instance Types Structure
  property_count: 0
  slug: ec2-auto-scaling-excluded-instance-types-structure
- name: Ec2 Auto Scaling Execute Policy Type Structure
  property_count: 5
  slug: ec2-auto-scaling-execute-policy-type-structure
- name: Ec2 Auto Scaling Exit Standby Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-exit-standby-answer-structure
- name: Ec2 Auto Scaling Exit Standby Query Structure
  property_count: 2
  slug: ec2-auto-scaling-exit-standby-query-structure
- name: Ec2 Auto Scaling Failed Scheduled Update Group Action Request Structure
  property_count: 3
  slug: ec2-auto-scaling-failed-scheduled-update-group-action-request-structure
- name: Ec2 Auto Scaling Failed Scheduled Update Group Action Requests Structure
  property_count: 0
  slug: ec2-auto-scaling-failed-scheduled-update-group-action-requests-structure
- name: Ec2 Auto Scaling Filter Structure
  property_count: 2
  slug: ec2-auto-scaling-filter-structure
- name: Ec2 Auto Scaling Filters Structure
  property_count: 0
  slug: ec2-auto-scaling-filters-structure
- name: Ec2 Auto Scaling Force Delete Structure
  property_count: 0
  slug: ec2-auto-scaling-force-delete-structure
- name: Ec2 Auto Scaling Get Predictive Scaling Forecast Answer Structure
  property_count: 3
  slug: ec2-auto-scaling-get-predictive-scaling-forecast-answer-structure
- name: Ec2 Auto Scaling Get Predictive Scaling Forecast Type Structure
  property_count: 4
  slug: ec2-auto-scaling-get-predictive-scaling-forecast-type-structure
- name: Ec2 Auto Scaling Global Timeout Structure
  property_count: 0
  slug: ec2-auto-scaling-global-timeout-structure
- name: Ec2 Auto Scaling Health Check Grace Period Structure
  property_count: 0
  slug: ec2-auto-scaling-health-check-grace-period-structure
- name: Ec2 Auto Scaling Heartbeat Timeout Structure
  property_count: 0
  slug: ec2-auto-scaling-heartbeat-timeout-structure
- name: Ec2 Auto Scaling Honor Cooldown Structure
  property_count: 0
  slug: ec2-auto-scaling-honor-cooldown-structure
- name: Ec2 Auto Scaling Include Deleted Groups Structure
  property_count: 0
  slug: ec2-auto-scaling-include-deleted-groups-structure
- name: Ec2 Auto Scaling Instance Generation Structure
  property_count: 0
  slug: ec2-auto-scaling-instance-generation-structure
- name: Ec2 Auto Scaling Instance Generations Structure
  property_count: 0
  slug: ec2-auto-scaling-instance-generations-structure
- name: Ec2 Auto Scaling Instance Ids Structure
  property_count: 0
  slug: ec2-auto-scaling-instance-ids-structure
- name: Ec2 Auto Scaling Instance Metadata Endpoint State Structure
  property_count: 0
  slug: ec2-auto-scaling-instance-metadata-endpoint-state-structure
- name: Ec2 Auto Scaling Instance Metadata Http Put Response Hop Limit Structure
  property_count: 0
  slug: ec2-auto-scaling-instance-metadata-http-put-response-hop-limit-structure
- name: Ec2 Auto Scaling Instance Metadata Http Tokens State Structure
  property_count: 0
  slug: ec2-auto-scaling-instance-metadata-http-tokens-state-structure
- name: Ec2 Auto Scaling Instance Metadata Options Structure
  property_count: 3
  slug: ec2-auto-scaling-instance-metadata-options-structure
- name: Ec2 Auto Scaling Instance Monitoring Structure
  property_count: 1
  slug: ec2-auto-scaling-instance-monitoring-structure
- name: Ec2 Auto Scaling Instance Protected Structure
  property_count: 0
  slug: ec2-auto-scaling-instance-protected-structure
- name: Ec2 Auto Scaling Instance Refresh Ids Structure
  property_count: 0
  slug: ec2-auto-scaling-instance-refresh-ids-structure
- name: Ec2 Auto Scaling Instance Refresh In Progress Fault Structure
  property_count: 0
  slug: ec2-auto-scaling-instance-refresh-in-progress-fault-structure
- name: Ec2 Auto Scaling Instance Refresh Live Pool Progress Structure
  property_count: 2
  slug: ec2-auto-scaling-instance-refresh-live-pool-progress-structure
- name: Ec2 Auto Scaling Instance Refresh Progress Details Structure
  property_count: 2
  slug: ec2-auto-scaling-instance-refresh-progress-details-structure
- name: Ec2 Auto Scaling Instance Refresh Status Structure
  property_count: 0
  slug: ec2-auto-scaling-instance-refresh-status-structure
- name: Ec2 Auto Scaling Instance Refresh Structure
  property_count: 12
  slug: ec2-auto-scaling-instance-refresh-structure
- name: Ec2 Auto Scaling Instance Refresh Warm Pool Progress Structure
  property_count: 2
  slug: ec2-auto-scaling-instance-refresh-warm-pool-progress-structure
- name: Ec2 Auto Scaling Instance Refreshes Structure
  property_count: 0
  slug: ec2-auto-scaling-instance-refreshes-structure
- name: Ec2 Auto Scaling Instance Requirements Structure
  property_count: 23
  slug: ec2-auto-scaling-instance-requirements-structure
- name: Ec2 Auto Scaling Instance Reuse Policy Structure
  property_count: 1
  slug: ec2-auto-scaling-instance-reuse-policy-structure
- name: Ec2 Auto Scaling Instance Structure
  property_count: 9
  slug: ec2-auto-scaling-instance-structure
- name: Ec2 Auto Scaling Instances Distribution Structure
  property_count: 6
  slug: ec2-auto-scaling-instances-distribution-structure
- name: Ec2 Auto Scaling Instances Structure
  property_count: 0
  slug: ec2-auto-scaling-instances-structure
- name: Ec2 Auto Scaling Instances To Update Structure
  property_count: 0
  slug: ec2-auto-scaling-instances-to-update-structure
- name: Ec2 Auto Scaling Int Percent Structure
  property_count: 0
  slug: ec2-auto-scaling-int-percent-structure
- name: Ec2 Auto Scaling Invalid Next Token Structure
  property_count: 0
  slug: ec2-auto-scaling-invalid-next-token-structure
- name: Ec2 Auto Scaling Irreversible Instance Refresh Fault Structure
  property_count: 0
  slug: ec2-auto-scaling-irreversible-instance-refresh-fault-structure
- name: Ec2 Auto Scaling Launch Configuration Name Type Structure
  property_count: 1
  slug: ec2-auto-scaling-launch-configuration-name-type-structure
- name: Ec2 Auto Scaling Launch Configuration Names Structure
  property_count: 0
  slug: ec2-auto-scaling-launch-configuration-names-structure
- name: Ec2 Auto Scaling Launch Configuration Names Type Structure
  property_count: 3
  slug: ec2-auto-scaling-launch-configuration-names-type-structure
- name: Ec2 Auto Scaling Launch Configuration Structure
  property_count: 20
  slug: ec2-auto-scaling-launch-configuration-structure
- name: Ec2 Auto Scaling Launch Configurations Structure
  property_count: 0
  slug: ec2-auto-scaling-launch-configurations-structure
- name: Ec2 Auto Scaling Launch Configurations Type Structure
  property_count: 2
  slug: ec2-auto-scaling-launch-configurations-type-structure
- name: Ec2 Auto Scaling Launch Template Name Structure
  property_count: 0
  slug: ec2-auto-scaling-launch-template-name-structure
- name: Ec2 Auto Scaling Launch Template Overrides Structure
  property_count: 4
  slug: ec2-auto-scaling-launch-template-overrides-structure
- name: Ec2 Auto Scaling Launch Template Specification Structure
  property_count: 3
  slug: ec2-auto-scaling-launch-template-specification-structure
- name: Ec2 Auto Scaling Launch Template Structure
  property_count: 2
  slug: ec2-auto-scaling-launch-template-structure
- name: Ec2 Auto Scaling Lifecycle Action Result Structure
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-action-result-structure
- name: Ec2 Auto Scaling Lifecycle Action Token Structure
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-action-token-structure
- name: Ec2 Auto Scaling Lifecycle Hook Names Structure
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-hook-names-structure
- name: Ec2 Auto Scaling Lifecycle Hook Specification Structure
  property_count: 7
  slug: ec2-auto-scaling-lifecycle-hook-specification-structure
- name: Ec2 Auto Scaling Lifecycle Hook Specifications Structure
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-hook-specifications-structure
- name: Ec2 Auto Scaling Lifecycle Hook Structure
  property_count: 9
  slug: ec2-auto-scaling-lifecycle-hook-structure
- name: Ec2 Auto Scaling Lifecycle Hooks Structure
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-hooks-structure
- name: Ec2 Auto Scaling Lifecycle State Structure
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-state-structure
- name: Ec2 Auto Scaling Lifecycle Transition Structure
  property_count: 0
  slug: ec2-auto-scaling-lifecycle-transition-structure
- name: Ec2 Auto Scaling Limit Exceeded Fault Structure
  property_count: 0
  slug: ec2-auto-scaling-limit-exceeded-fault-structure
- name: Ec2 Auto Scaling Load Balancer Names Structure
  property_count: 0
  slug: ec2-auto-scaling-load-balancer-names-structure
- name: Ec2 Auto Scaling Load Balancer State Structure
  property_count: 2
  slug: ec2-auto-scaling-load-balancer-state-structure
- name: Ec2 Auto Scaling Load Balancer States Structure
  property_count: 0
  slug: ec2-auto-scaling-load-balancer-states-structure
- name: Ec2 Auto Scaling Load Balancer Target Group State Structure
  property_count: 2
  slug: ec2-auto-scaling-load-balancer-target-group-state-structure
- name: Ec2 Auto Scaling Load Balancer Target Group States Structure
  property_count: 0
  slug: ec2-auto-scaling-load-balancer-target-group-states-structure
- name: Ec2 Auto Scaling Load Forecast Structure
  property_count: 3
  slug: ec2-auto-scaling-load-forecast-structure
- name: Ec2 Auto Scaling Load Forecasts Structure
  property_count: 0
  slug: ec2-auto-scaling-load-forecasts-structure
- name: Ec2 Auto Scaling Local Storage Structure
  property_count: 0
  slug: ec2-auto-scaling-local-storage-structure
- name: Ec2 Auto Scaling Local Storage Type Structure
  property_count: 0
  slug: ec2-auto-scaling-local-storage-type-structure
- name: Ec2 Auto Scaling Local Storage Types Structure
  property_count: 0
  slug: ec2-auto-scaling-local-storage-types-structure
- name: Ec2 Auto Scaling Max Group Prepared Capacity Structure
  property_count: 0
  slug: ec2-auto-scaling-max-group-prepared-capacity-structure
- name: Ec2 Auto Scaling Max Instance Lifetime Structure
  property_count: 0
  slug: ec2-auto-scaling-max-instance-lifetime-structure
- name: Ec2 Auto Scaling Max Number Of Auto Scaling Groups Structure
  property_count: 0
  slug: ec2-auto-scaling-max-number-of-auto-scaling-groups-structure
- name: Ec2 Auto Scaling Max Number Of Launch Configurations Structure
  property_count: 0
  slug: ec2-auto-scaling-max-number-of-launch-configurations-structure
- name: Ec2 Auto Scaling Max Records Structure
  property_count: 0
  slug: ec2-auto-scaling-max-records-structure
- name: Ec2 Auto Scaling Memory Gi B Per V Cpu Request Structure
  property_count: 2
  slug: ec2-auto-scaling-memory-gi-b-per-v-cpu-request-structure
- name: Ec2 Auto Scaling Memory Mi B Request Structure
  property_count: 2
  slug: ec2-auto-scaling-memory-mi-b-request-structure
- name: Ec2 Auto Scaling Metric Collection Type Structure
  property_count: 1
  slug: ec2-auto-scaling-metric-collection-type-structure
- name: Ec2 Auto Scaling Metric Collection Types Structure
  property_count: 0
  slug: ec2-auto-scaling-metric-collection-types-structure
- name: Ec2 Auto Scaling Metric Data Queries Structure
  property_count: 0
  slug: ec2-auto-scaling-metric-data-queries-structure
- name: Ec2 Auto Scaling Metric Data Query Structure
  property_count: 5
  slug: ec2-auto-scaling-metric-data-query-structure
- name: Ec2 Auto Scaling Metric Dimension Name Structure
  property_count: 0
  slug: ec2-auto-scaling-metric-dimension-name-structure
- name: Ec2 Auto Scaling Metric Dimension Structure
  property_count: 2
  slug: ec2-auto-scaling-metric-dimension-structure
- name: Ec2 Auto Scaling Metric Dimension Value Structure
  property_count: 0
  slug: ec2-auto-scaling-metric-dimension-value-structure
- name: Ec2 Auto Scaling Metric Dimensions Structure
  property_count: 0
  slug: ec2-auto-scaling-metric-dimensions-structure
- name: Ec2 Auto Scaling Metric Granularity Type Structure
  property_count: 1
  slug: ec2-auto-scaling-metric-granularity-type-structure
- name: Ec2 Auto Scaling Metric Granularity Types Structure
  property_count: 0
  slug: ec2-auto-scaling-metric-granularity-types-structure
- name: Ec2 Auto Scaling Metric Name Structure
  property_count: 0
  slug: ec2-auto-scaling-metric-name-structure
- name: Ec2 Auto Scaling Metric Namespace Structure
  property_count: 0
  slug: ec2-auto-scaling-metric-namespace-structure
- name: Ec2 Auto Scaling Metric Scale Structure
  property_count: 0
  slug: ec2-auto-scaling-metric-scale-structure
- name: Ec2 Auto Scaling Metric Stat Structure
  property_count: 3
  slug: ec2-auto-scaling-metric-stat-structure
- name: Ec2 Auto Scaling Metric Statistic Structure
  property_count: 0
  slug: ec2-auto-scaling-metric-statistic-structure
- name: Ec2 Auto Scaling Metric Structure
  property_count: 3
  slug: ec2-auto-scaling-metric-structure
- name: Ec2 Auto Scaling Metric Type Structure
  property_count: 0
  slug: ec2-auto-scaling-metric-type-structure
- name: Ec2 Auto Scaling Metric Unit Structure
  property_count: 0
  slug: ec2-auto-scaling-metric-unit-structure
- name: Ec2 Auto Scaling Metrics Structure
  property_count: 0
  slug: ec2-auto-scaling-metrics-structure
- name: Ec2 Auto Scaling Min Adjustment Magnitude Structure
  property_count: 0
  slug: ec2-auto-scaling-min-adjustment-magnitude-structure
- name: Ec2 Auto Scaling Min Adjustment Step Structure
  property_count: 0
  slug: ec2-auto-scaling-min-adjustment-step-structure
- name: Ec2 Auto Scaling Mixed Instance Spot Price Structure
  property_count: 0
  slug: ec2-auto-scaling-mixed-instance-spot-price-structure
- name: Ec2 Auto Scaling Mixed Instances Policy Structure
  property_count: 2
  slug: ec2-auto-scaling-mixed-instances-policy-structure
- name: Ec2 Auto Scaling Monitoring Enabled Structure
  property_count: 0
  slug: ec2-auto-scaling-monitoring-enabled-structure
- name: Ec2 Auto Scaling Network Bandwidth Gbps Request Structure
  property_count: 2
  slug: ec2-auto-scaling-network-bandwidth-gbps-request-structure
- name: Ec2 Auto Scaling Network Interface Count Request Structure
  property_count: 2
  slug: ec2-auto-scaling-network-interface-count-request-structure
- name: Ec2 Auto Scaling No Device Structure
  property_count: 0
  slug: ec2-auto-scaling-no-device-structure
- name: Ec2 Auto Scaling Non Zero Int Percent Structure
  property_count: 0
  slug: ec2-auto-scaling-non-zero-int-percent-structure
- name: Ec2 Auto Scaling Notification Configuration Structure
  property_count: 3
  slug: ec2-auto-scaling-notification-configuration-structure
- name: Ec2 Auto Scaling Notification Configurations Structure
  property_count: 0
  slug: ec2-auto-scaling-notification-configurations-structure
- name: Ec2 Auto Scaling Notification Target Resource Name Structure
  property_count: 0
  slug: ec2-auto-scaling-notification-target-resource-name-structure
- name: Ec2 Auto Scaling Nullable Boolean Structure
  property_count: 0
  slug: ec2-auto-scaling-nullable-boolean-structure
- name: Ec2 Auto Scaling Nullable Positive Double Structure
  property_count: 0
  slug: ec2-auto-scaling-nullable-positive-double-structure
- name: Ec2 Auto Scaling Nullable Positive Integer Structure
  property_count: 0
  slug: ec2-auto-scaling-nullable-positive-integer-structure
- name: Ec2 Auto Scaling Number Of Auto Scaling Groups Structure
  property_count: 0
  slug: ec2-auto-scaling-number-of-auto-scaling-groups-structure
- name: Ec2 Auto Scaling Number Of Launch Configurations Structure
  property_count: 0
  slug: ec2-auto-scaling-number-of-launch-configurations-structure
- name: Ec2 Auto Scaling On Demand Base Capacity Structure
  property_count: 0
  slug: ec2-auto-scaling-on-demand-base-capacity-structure
- name: Ec2 Auto Scaling On Demand Percentage Above Base Capacity Structure
  property_count: 0
  slug: ec2-auto-scaling-on-demand-percentage-above-base-capacity-structure
- name: Ec2 Auto Scaling Overrides Structure
  property_count: 0
  slug: ec2-auto-scaling-overrides-structure
- name: Ec2 Auto Scaling Policies Type Structure
  property_count: 2
  slug: ec2-auto-scaling-policies-type-structure
- name: Ec2 Auto Scaling Policy Arn Type Structure
  property_count: 2
  slug: ec2-auto-scaling-policy-arn-type-structure
- name: Ec2 Auto Scaling Policy Increment Structure
  property_count: 0
  slug: ec2-auto-scaling-policy-increment-structure
- name: Ec2 Auto Scaling Policy Names Structure
  property_count: 0
  slug: ec2-auto-scaling-policy-names-structure
- name: Ec2 Auto Scaling Policy Types Structure
  property_count: 0
  slug: ec2-auto-scaling-policy-types-structure
- name: Ec2 Auto Scaling Predefined Load Metric Type Structure
  property_count: 0
  slug: ec2-auto-scaling-predefined-load-metric-type-structure
- name: Ec2 Auto Scaling Predefined Metric Pair Type Structure
  property_count: 0
  slug: ec2-auto-scaling-predefined-metric-pair-type-structure
- name: Ec2 Auto Scaling Predefined Metric Specification Structure
  property_count: 2
  slug: ec2-auto-scaling-predefined-metric-specification-structure
- name: Ec2 Auto Scaling Predefined Scaling Metric Type Structure
  property_count: 0
  slug: ec2-auto-scaling-predefined-scaling-metric-type-structure
- name: Ec2 Auto Scaling Predictive Scaling Configuration Structure
  property_count: 5
  slug: ec2-auto-scaling-predictive-scaling-configuration-structure
- name: Ec2 Auto Scaling Predictive Scaling Customized Capacity Metric Structure
  property_count: 1
  slug: ec2-auto-scaling-predictive-scaling-customized-capacity-metric-structure
- name: Ec2 Auto Scaling Predictive Scaling Customized Load Metric Structure
  property_count: 1
  slug: ec2-auto-scaling-predictive-scaling-customized-load-metric-structure
- name: Ec2 Auto Scaling Predictive Scaling Customized Scaling Metric Structure
  property_count: 1
  slug: ec2-auto-scaling-predictive-scaling-customized-scaling-metric-structure
- name: Ec2 Auto Scaling Predictive Scaling Forecast Timestamps Structure
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-forecast-timestamps-structure
- name: Ec2 Auto Scaling Predictive Scaling Forecast Values Structure
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-forecast-values-structure
- name: Ec2 Auto Scaling Predictive Scaling Max Capacity Breach Behavior Structure
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-max-capacity-breach-behavior-structure
- name: Ec2 Auto Scaling Predictive Scaling Max Capacity Buffer Structure
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-max-capacity-buffer-structure
- name: Ec2 Auto Scaling Predictive Scaling Metric Specification Structure
  property_count: 7
  slug: ec2-auto-scaling-predictive-scaling-metric-specification-structure
- name: Ec2 Auto Scaling Predictive Scaling Metric Specifications Structure
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-metric-specifications-structure
- name: Ec2 Auto Scaling Predictive Scaling Mode Structure
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-mode-structure
- name: Ec2 Auto Scaling Predictive Scaling Predefined Load Metric Structure
  property_count: 2
  slug: ec2-auto-scaling-predictive-scaling-predefined-load-metric-structure
- name: Ec2 Auto Scaling Predictive Scaling Predefined Metric Pair Structure
  property_count: 2
  slug: ec2-auto-scaling-predictive-scaling-predefined-metric-pair-structure
- name: Ec2 Auto Scaling Predictive Scaling Predefined Scaling Metric Structure
  property_count: 2
  slug: ec2-auto-scaling-predictive-scaling-predefined-scaling-metric-structure
- name: Ec2 Auto Scaling Predictive Scaling Scheduling Buffer Time Structure
  property_count: 0
  slug: ec2-auto-scaling-predictive-scaling-scheduling-buffer-time-structure
- name: Ec2 Auto Scaling Process Names Structure
  property_count: 0
  slug: ec2-auto-scaling-process-names-structure
- name: Ec2 Auto Scaling Process Type Structure
  property_count: 1
  slug: ec2-auto-scaling-process-type-structure
- name: Ec2 Auto Scaling Processes Structure
  property_count: 0
  slug: ec2-auto-scaling-processes-structure
- name: Ec2 Auto Scaling Processes Type Structure
  property_count: 1
  slug: ec2-auto-scaling-processes-type-structure
- name: Ec2 Auto Scaling Progress Structure
  property_count: 0
  slug: ec2-auto-scaling-progress-structure
- name: Ec2 Auto Scaling Propagate At Launch Structure
  property_count: 0
  slug: ec2-auto-scaling-propagate-at-launch-structure
- name: Ec2 Auto Scaling Protected From Scale In Structure
  property_count: 0
  slug: ec2-auto-scaling-protected-from-scale-in-structure
- name: Ec2 Auto Scaling Put Lifecycle Hook Answer Structure
  property_count: 0
  slug: ec2-auto-scaling-put-lifecycle-hook-answer-structure
- name: Ec2 Auto Scaling Put Lifecycle Hook Type Structure
  property_count: 8
  slug: ec2-auto-scaling-put-lifecycle-hook-type-structure
- name: Ec2 Auto Scaling Put Notification Configuration Type Structure
  property_count: 3
  slug: ec2-auto-scaling-put-notification-configuration-type-structure
- name: Ec2 Auto Scaling Put Scaling Policy Type Structure
  property_count: 14
  slug: ec2-auto-scaling-put-scaling-policy-type-structure
- name: Ec2 Auto Scaling Put Scheduled Update Group Action Type Structure
  property_count: 10
  slug: ec2-auto-scaling-put-scheduled-update-group-action-type-structure
- name: Ec2 Auto Scaling Put Warm Pool Answer Structure
  property_count: 0
  slug: ec2-auto-scaling-put-warm-pool-answer-structure
- name: Ec2 Auto Scaling Put Warm Pool Type Structure
  property_count: 5
  slug: ec2-auto-scaling-put-warm-pool-type-structure
- name: Ec2 Auto Scaling Record Lifecycle Action Heartbeat Answer Structure
  property_count: 0
  slug: ec2-auto-scaling-record-lifecycle-action-heartbeat-answer-structure
- name: Ec2 Auto Scaling Record Lifecycle Action Heartbeat Type Structure
  property_count: 4
  slug: ec2-auto-scaling-record-lifecycle-action-heartbeat-type-structure
- name: Ec2 Auto Scaling Refresh Instance Warmup Structure
  property_count: 0
  slug: ec2-auto-scaling-refresh-instance-warmup-structure
- name: Ec2 Auto Scaling Refresh Preferences Structure
  property_count: 8
  slug: ec2-auto-scaling-refresh-preferences-structure
- name: Ec2 Auto Scaling Refresh Strategy Structure
  property_count: 0
  slug: ec2-auto-scaling-refresh-strategy-structure
- name: Ec2 Auto Scaling Resource Contention Fault Structure
  property_count: 0
  slug: ec2-auto-scaling-resource-contention-fault-structure
- name: Ec2 Auto Scaling Resource In Use Fault Structure
  property_count: 0
  slug: ec2-auto-scaling-resource-in-use-fault-structure
- name: Ec2 Auto Scaling Resource Name Structure
  property_count: 0
  slug: ec2-auto-scaling-resource-name-structure
- name: Ec2 Auto Scaling Return Data Structure
  property_count: 0
  slug: ec2-auto-scaling-return-data-structure
- name: Ec2 Auto Scaling Reuse On Scale In Structure
  property_count: 0
  slug: ec2-auto-scaling-reuse-on-scale-in-structure
- name: Ec2 Auto Scaling Rollback Details Structure
  property_count: 5
  slug: ec2-auto-scaling-rollback-details-structure
- name: Ec2 Auto Scaling Rollback Instance Refresh Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-rollback-instance-refresh-answer-structure
- name: Ec2 Auto Scaling Rollback Instance Refresh Type Structure
  property_count: 1
  slug: ec2-auto-scaling-rollback-instance-refresh-type-structure
- name: Ec2 Auto Scaling Scale In Protected Instances Structure
  property_count: 0
  slug: ec2-auto-scaling-scale-in-protected-instances-structure
- name: Ec2 Auto Scaling Scaling Activity In Progress Fault Structure
  property_count: 0
  slug: ec2-auto-scaling-scaling-activity-in-progress-fault-structure
- name: Ec2 Auto Scaling Scaling Activity Status Code Structure
  property_count: 0
  slug: ec2-auto-scaling-scaling-activity-status-code-structure
- name: Ec2 Auto Scaling Scaling Policies Structure
  property_count: 0
  slug: ec2-auto-scaling-scaling-policies-structure
- name: Ec2 Auto Scaling Scaling Policy Enabled Structure
  property_count: 0
  slug: ec2-auto-scaling-scaling-policy-enabled-structure
- name: Ec2 Auto Scaling Scaling Policy Structure
  property_count: 16
  slug: ec2-auto-scaling-scaling-policy-structure
- name: Ec2 Auto Scaling Scaling Process Query Structure
  property_count: 2
  slug: ec2-auto-scaling-scaling-process-query-structure
- name: Ec2 Auto Scaling Scheduled Action Names Structure
  property_count: 0
  slug: ec2-auto-scaling-scheduled-action-names-structure
- name: Ec2 Auto Scaling Scheduled Actions Type Structure
  property_count: 2
  slug: ec2-auto-scaling-scheduled-actions-type-structure
- name: Ec2 Auto Scaling Scheduled Update Group Action Request Structure
  property_count: 8
  slug: ec2-auto-scaling-scheduled-update-group-action-request-structure
- name: Ec2 Auto Scaling Scheduled Update Group Action Requests Structure
  property_count: 0
  slug: ec2-auto-scaling-scheduled-update-group-action-requests-structure
- name: Ec2 Auto Scaling Scheduled Update Group Action Structure
  property_count: 11
  slug: ec2-auto-scaling-scheduled-update-group-action-structure
- name: Ec2 Auto Scaling Scheduled Update Group Actions Structure
  property_count: 0
  slug: ec2-auto-scaling-scheduled-update-group-actions-structure
- name: Ec2 Auto Scaling Security Groups Structure
  property_count: 0
  slug: ec2-auto-scaling-security-groups-structure
- name: Ec2 Auto Scaling Service Linked Role Failure Structure
  property_count: 0
  slug: ec2-auto-scaling-service-linked-role-failure-structure
- name: Ec2 Auto Scaling Set Desired Capacity Type Structure
  property_count: 3
  slug: ec2-auto-scaling-set-desired-capacity-type-structure
- name: Ec2 Auto Scaling Set Instance Health Query Structure
  property_count: 3
  slug: ec2-auto-scaling-set-instance-health-query-structure
- name: Ec2 Auto Scaling Set Instance Protection Answer Structure
  property_count: 0
  slug: ec2-auto-scaling-set-instance-protection-answer-structure
- name: Ec2 Auto Scaling Set Instance Protection Query Structure
  property_count: 3
  slug: ec2-auto-scaling-set-instance-protection-query-structure
- name: Ec2 Auto Scaling Should Decrement Desired Capacity Structure
  property_count: 0
  slug: ec2-auto-scaling-should-decrement-desired-capacity-structure
- name: Ec2 Auto Scaling Should Respect Grace Period Structure
  property_count: 0
  slug: ec2-auto-scaling-should-respect-grace-period-structure
- name: Ec2 Auto Scaling Skip Matching Structure
  property_count: 0
  slug: ec2-auto-scaling-skip-matching-structure
- name: Ec2 Auto Scaling Spot Instance Pools Structure
  property_count: 0
  slug: ec2-auto-scaling-spot-instance-pools-structure
- name: Ec2 Auto Scaling Spot Price Structure
  property_count: 0
  slug: ec2-auto-scaling-spot-price-structure
- name: Ec2 Auto Scaling Standby Instances Structure
  property_count: 0
  slug: ec2-auto-scaling-standby-instances-structure
- name: Ec2 Auto Scaling Start Instance Refresh Answer Structure
  property_count: 1
  slug: ec2-auto-scaling-start-instance-refresh-answer-structure
- name: Ec2 Auto Scaling Start Instance Refresh Type Structure
  property_count: 4
  slug: ec2-auto-scaling-start-instance-refresh-type-structure
- name: Ec2 Auto Scaling Step Adjustment Structure
  property_count: 3
  slug: ec2-auto-scaling-step-adjustment-structure
- name: Ec2 Auto Scaling Step Adjustments Structure
  property_count: 0
  slug: ec2-auto-scaling-step-adjustments-structure
- name: Ec2 Auto Scaling Suspended Process Structure
  property_count: 2
  slug: ec2-auto-scaling-suspended-process-structure
- name: Ec2 Auto Scaling Suspended Processes Structure
  property_count: 0
  slug: ec2-auto-scaling-suspended-processes-structure
- name: Ec2 Auto Scaling Tag Description List Structure
  property_count: 0
  slug: ec2-auto-scaling-tag-description-list-structure
- name: Ec2 Auto Scaling Tag Description Structure
  property_count: 5
  slug: ec2-auto-scaling-tag-description-structure
- name: Ec2 Auto Scaling Tag Key Structure
  property_count: 0
  slug: ec2-auto-scaling-tag-key-structure
- name: Ec2 Auto Scaling Tag Structure
  property_count: 5
  slug: ec2-auto-scaling-tag-structure
- name: Ec2 Auto Scaling Tag Value Structure
  property_count: 0
  slug: ec2-auto-scaling-tag-value-structure
- name: Ec2 Auto Scaling Tags Structure
  property_count: 0
  slug: ec2-auto-scaling-tags-structure
- name: Ec2 Auto Scaling Tags Type Structure
  property_count: 2
  slug: ec2-auto-scaling-tags-type-structure
- name: Ec2 Auto Scaling Target Group Ar Ns Structure
  property_count: 0
  slug: ec2-auto-scaling-target-group-ar-ns-structure
- name: Ec2 Auto Scaling Target Tracking Configuration Structure
  property_count: 4
  slug: ec2-auto-scaling-target-tracking-configuration-structure
- name: Ec2 Auto Scaling Target Tracking Metric Data Queries Structure
  property_count: 0
  slug: ec2-auto-scaling-target-tracking-metric-data-queries-structure
- name: Ec2 Auto Scaling Target Tracking Metric Data Query Structure
  property_count: 5
  slug: ec2-auto-scaling-target-tracking-metric-data-query-structure
- name: Ec2 Auto Scaling Target Tracking Metric Stat Structure
  property_count: 3
  slug: ec2-auto-scaling-target-tracking-metric-stat-structure
- name: Ec2 Auto Scaling Terminate Instance In Auto Scaling Group Type Structure
  property_count: 2
  slug: ec2-auto-scaling-terminate-instance-in-auto-scaling-group-type-structure
- name: Ec2 Auto Scaling Termination Policies Structure
  property_count: 0
  slug: ec2-auto-scaling-termination-policies-structure
- name: Ec2 Auto Scaling Timestamp Type Structure
  property_count: 0
  slug: ec2-auto-scaling-timestamp-type-structure
- name: Ec2 Auto Scaling Total Local Storage Gb Request Structure
  property_count: 2
  slug: ec2-auto-scaling-total-local-storage-gb-request-structure
- name: Ec2 Auto Scaling Traffic Source Identifier Structure
  property_count: 2
  slug: ec2-auto-scaling-traffic-source-identifier-structure
- name: Ec2 Auto Scaling Traffic Source State Structure
  property_count: 4
  slug: ec2-auto-scaling-traffic-source-state-structure
- name: Ec2 Auto Scaling Traffic Source States Structure
  property_count: 0
  slug: ec2-auto-scaling-traffic-source-states-structure
- name: Ec2 Auto Scaling Traffic Sources Structure
  property_count: 0
  slug: ec2-auto-scaling-traffic-sources-structure
- name: Ec2 Auto Scaling Update Auto Scaling Group Type Structure
  property_count: 21
  slug: ec2-auto-scaling-update-auto-scaling-group-type-structure
- name: Ec2 Auto Scaling V Cpu Count Request Structure
  property_count: 2
  slug: ec2-auto-scaling-v-cpu-count-request-structure
- name: Ec2 Auto Scaling Values Structure
  property_count: 0
  slug: ec2-auto-scaling-values-structure
- name: Ec2 Auto Scaling Warm Pool Configuration Structure
  property_count: 5
  slug: ec2-auto-scaling-warm-pool-configuration-structure
- name: Ec2 Auto Scaling Warm Pool Min Size Structure
  property_count: 0
  slug: ec2-auto-scaling-warm-pool-min-size-structure
- name: Ec2 Auto Scaling Warm Pool Size Structure
  property_count: 0
  slug: ec2-auto-scaling-warm-pool-size-structure
- name: Ec2 Auto Scaling Warm Pool State Structure
  property_count: 0
  slug: ec2-auto-scaling-warm-pool-state-structure
- name: Ec2 Auto Scaling Warm Pool Status Structure
  property_count: 0
  slug: ec2-auto-scaling-warm-pool-status-structure
- name: Ec2 Auto Scaling Xml String Max Len1023 Structure
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len1023-structure
- name: Ec2 Auto Scaling Xml String Max Len1600 Structure
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len1600-structure
- name: Ec2 Auto Scaling Xml String Max Len19 Structure
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len19-structure
- name: Ec2 Auto Scaling Xml String Max Len2047 Structure
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len2047-structure
- name: Ec2 Auto Scaling Xml String Max Len255 Structure
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len255-structure
- name: Ec2 Auto Scaling Xml String Max Len32 Structure
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len32-structure
- name: Ec2 Auto Scaling Xml String Max Len511 Structure
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len511-structure
- name: Ec2 Auto Scaling Xml String Max Len64 Structure
  property_count: 0
  slug: ec2-auto-scaling-xml-string-max-len64-structure
- name: Ec2 Auto Scaling Xml String Metric Label Structure
  property_count: 0
  slug: ec2-auto-scaling-xml-string-metric-label-structure
- name: Ec2 Auto Scaling Xml String Metric Stat Structure
  property_count: 0
  slug: ec2-auto-scaling-xml-string-metric-stat-structure
- name: Ec2 Auto Scaling Xml String Structure
  property_count: 0
  slug: ec2-auto-scaling-xml-string-structure
- name: Ec2 Auto Scaling Xml String User Data Structure
  property_count: 0
  slug: ec2-auto-scaling-xml-string-user-data-structure
jsonld:
- class_count: 48
  name: Amazon Ec2 Auto Scaling Context
  property_count: 200
  slug: amazon-ec2-auto-scaling-context
layout: provider
modified: '2026-09-15'
name: Amazon EC2 Auto Scaling
nav: Providers
network: true
overview: 'Amazon EC2 Auto Scaling is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including Ec2 Auto Scaling Auto Scaling Group API, Ec2 Auto Scaling Launch Configuration API, Ec2 Auto Scaling Lifecycle Hook API, and 9 more. Tagged areas include Amazon Web Services, Auto-Scaling, Compute, EC2, and High Availability.


  The Amazon EC2 Auto Scaling catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon EC2 Auto Scaling''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 64 more developer resources.'
plans:
- name: Amazon EC2 Auto Scaling Plans Pricing
  plan_count: 1
  slug: amazon-ec2-auto-scaling-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Amazon EC2 Auto Scaling Rate Limits
  slug: amazon-ec2-auto-scaling-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon EC2 Auto Scaling — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-ec2-auto-scaling-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon EC2 Auto Scaling API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: amazon-ec2-auto-scaling-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Amazon EC2 Auto Scaling API Rules
  rule_count: 22
  severity_counts:
    error: 10
    hint: 0
    info: 0
    warn: 12
  slug: amazon-ec2-auto-scaling-spectral-rules
score:
  band: exemplar
  composite: 78.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 72.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.3
  coverage:
    artifact_dirs: 49
    catalog_earned: 80.0
    catalog_earned_first_party: 8.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 83.4
    developer_ergonomics: 85.0
    discoverability: 91.1
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/amazon-ec2-auto-scaling/amazon-ec2-auto-scaling-2026-07-25T200006.png
security:
- kind: authentication
  name: Amazon EC2 Auto Scaling Authentication
  slug: amazon-ec2-auto-scaling-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon EC2 Auto Scaling Domain Security
  slug: amazon-ec2-auto-scaling-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon EC2 Auto Scaling Vulnerability Disclosure
  slug: amazon-ec2-auto-scaling-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon EC2 Auto Scaling Trust Center
  slug: amazon-ec2-auto-scaling-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 3
skills:
- name: configure-scaling-policy
  slug: amazon-ec2-auto-scaling-configure-scaling-policy
  url: https://artifacts.apis.io/amazon-ec2-auto-scaling/skills/amazon-ec2-auto-scaling-configure-scaling-policy.md
- name: roll-out-instance-refresh
  slug: amazon-ec2-auto-scaling-roll-out-instance-refresh
  url: https://artifacts.apis.io/amazon-ec2-auto-scaling/skills/amazon-ec2-auto-scaling-roll-out-instance-refresh.md
- name: scale-auto-scaling-group
  slug: amazon-ec2-auto-scaling-scale-auto-scaling-group
  url: https://artifacts.apis.io/amazon-ec2-auto-scaling/skills/amazon-ec2-auto-scaling-scale-auto-scaling-group.md
slug: amazon-ec2-auto-scaling
tags:
- Amazon Web Services
- Auto-Scaling
- Compute
- EC2
- High Availability
- Scaling
use_cases:
- description: Automatically scale web server fleets to handle variable HTTP traffic loads without over-provisioning.
  name: Web Application Scaling
- description: Scale compute capacity up when jobs arrive and down when completed to minimize costs for batch workloads.
  name: Batch Processing
- description: Independently scale each microservice based on its own traffic patterns and resource utilization.
  name: Microservices Autoscaling
- description: Combine Spot and On-Demand instances to reduce EC2 costs while maintaining availability.
  name: Cost Optimization
- description: Use instance refresh to gradually replace old instances with new ones for zero-downtime deployments.
  name: Blue/Green Deployments
website: https://aws.amazon.com/ec2/autoscaling/
---
