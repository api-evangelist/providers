---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: false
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
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 4
  name: Amazon Incident Manager Agentic Access
  operation_count: 68
  slug: amazon-incident-manager-agentic-access
  summary_line: 68 operations · 40 acting · 4 human-in-the-loop
api_count: 34
apis:
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The DeleteResourcePolicy API from Amazon Incident Manager — 1 operation(s) for deleteresourcepolicy.
  name: Amazon Incident Manager DeleteResourcePolicy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a resource policy from a shared resource
    question: How do I stop sharing an Incident Manager resource with another account by deleting its resource policy?
  phrasing_ops: 1
  slug: amazon-incident-manager-deleteresourcepolicy-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The PutResourcePolicy API from Amazon Incident Manager — 1 operation(s) for putresourcepolicy.
  name: Amazon Incident Manager PutResourcePolicy API
  phrasing_intents:
  - id: PutResourcePolicy
    intent: Share a response plan with RAM
    question: How do I share a response plan with another account using RAM?
  phrasing_ops: 1
  slug: amazon-incident-manager-putresourcepolicy-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon Incident Manager — 2 operation(s) for tags.
  name: Amazon Incident Manager Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a response plan or incident
    question: Which tags are attached to a response plan?
  - id: TagResource
    intent: Add tags to a response plan
    question: How do I tag a response plan?
  - id: UntagResource
    intent: Remove tags from a response plan
    question: How do I remove a tag from a response plan?
  - id: ListTagsForResource
    intent: List tags on an Incident Manager resource
    question: Which tags are applied to a contact, escalation plan or rotation?
  phrasing_ops: 4
  slug: amazon-incident-manager-tags-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The DeleteReplicationSet API from Amazon Incident Manager — 1 operation(s) for deletereplicationset.
  name: Amazon Incident Manager Delete Replication Set API
  phrasing_intents:
  - id: DeleteReplicationSet
    intent: Delete an Incident Manager replication set
    question: How do I delete a replication set and all its Incident Manager data?
  phrasing_ops: 1
  slug: amazon-incident-manager-deletereplicationset-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The GetIncidentRecord API from Amazon Incident Manager — 1 operation(s) for getincidentrecord.
  name: Amazon Incident Manager Get Incident Record API
  phrasing_intents:
  - id: GetIncidentRecord
    intent: Get an incident record
    question: How do I look up the details of an incident record by its ARN?
  phrasing_ops: 1
  slug: amazon-incident-manager-getincidentrecord-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The GetReplicationSet API from Amazon Incident Manager — 1 operation(s) for getreplicationset.
  name: Amazon Incident Manager Get Replication Set API
  phrasing_intents:
  - id: GetReplicationSet
    intent: Get an Incident Manager replication set
    question: Which regions does my Incident Manager replication set cover?
  phrasing_ops: 1
  slug: amazon-incident-manager-getreplicationset-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The GetResourcePolicies API from Amazon Incident Manager — 1 operation(s) for getresourcepolicies.
  name: Amazon Incident Manager Get Resource Policies API
  phrasing_intents:
  - id: GetResourcePolicies
    intent: Get the resource policy on a response plan
    question: Which resource policy is attached to my response plan?
  phrasing_ops: 1
  slug: amazon-incident-manager-getresourcepolicies-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The GetResponsePlan API from Amazon Incident Manager — 1 operation(s) for getresponseplan.
  name: Amazon Incident Manager Get Response Plan API
  phrasing_intents:
  - id: GetResponsePlan
    intent: Get a response plan
    question: How do I look up the details of a response plan by its ARN?
  phrasing_ops: 1
  slug: amazon-incident-manager-getresponseplan-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The GetTimelineEvent API from Amazon Incident Manager — 1 operation(s) for gettimelineevent.
  name: Amazon Incident Manager Get Timeline Event API
  phrasing_intents:
  - id: GetTimelineEvent
    intent: Get a timeline event on an incident
    question: How do I read a single timeline event from an incident?
  phrasing_ops: 1
  slug: amazon-incident-manager-gettimelineevent-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Incident Manager Contact API from Amazon Incident Manager — 5 operation(s) for incident manager contact.
  name: Amazon Incident Manager Incident Manager Contact API
  phrasing_intents:
  - id: CreateContact
    intent: Create a contact or escalation plan
    question: How do I add a person to Incident Manager so they get notified during an incident?
  - id: DeleteContact
    intent: Delete a contact or escalation plan
    question: How do I remove a contact from Incident Manager?
  - id: GetContact
    intent: Get a contact or escalation plan
    question: What does a particular contact or escalation plan contain?
  - id: ListContacts
    intent: List contacts and escalation plans
    question: Which contacts and escalation plans exist in Incident Manager?
  - id: UpdateContact
    intent: Update a contact or escalation plan
    question: How do I rename a contact?
  phrasing_ops: 5
  slug: amazon-incident-manager-contact-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Incident Manager Contact Channel API from Amazon Incident Manager — 5 operation(s) for incident manager contact channel.
  name: Amazon Incident Manager Incident Manager Contact Channel API
  phrasing_intents:
  - id: CreateContactChannel
    intent: Add a contact channel to a contact
    question: How do I add an SMS or email channel so Incident Manager can reach a contact?
  - id: DeleteContactChannel
    intent: Delete a contact channel
    question: How do I stop Incident Manager from engaging a contact channel?
  - id: GetContactChannel
    intent: Get a contact channel's details
    question: What type and address does a specific contact channel use?
  - id: ListContactChannels
    intent: List a contact's contact channels
    question: Which contact channels are set up for a particular contact?
  - id: UpdateContactChannel
    intent: Update a contact channel
    question: How do I change the address of an existing contact channel?
  phrasing_ops: 5
  slug: amazon-incident-manager-contact-channel-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Incident Manager Engagement API from Amazon Incident Manager — 4 operation(s) for incident manager engagement.
  name: Amazon Incident Manager Incident Manager Engagement API
  phrasing_intents:
  - id: DescribeEngagement
    intent: Describe an incident engagement
    question: What happened during a specific engagement in an incident?
  - id: ListEngagements
    intent: List engagements in an incident
    question: Which contacts were engaged during an incident?
  - id: StartEngagement
    intent: Engage a contact or escalation plan
    question: How do I notify a contact or escalation plan during an incident?
  - id: StopEngagement
    intent: Stop an ongoing engagement
    question: Can I stop an engagement before it finishes?
  phrasing_ops: 4
  slug: amazon-incident-manager-engagement-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Incident Manager Operations API from Amazon Incident Manager — 11 operation(s) for incident manager operations.
  name: Amazon Incident Manager Incident Manager Operations API
  phrasing_intents:
  - id: ActivateContactChannel
    intent: Activate a contact channel
    question: How do I activate a contact channel so Incident Manager can engage it?
  - id: DeactivateContactChannel
    intent: Deactivate a contact channel
    question: How do I stop Incident Manager from engaging a contact channel?
  - id: BatchGetIncidentFindings
    intent: Get details of several incident findings
    question: What changes like CloudFormation or CodeDeploy are listed as findings for an incident?
  - id: ListIncidentFindings
    intent: List findings for an incident
    question: Which recent application changes are listed as findings for an incident?
  - id: GetContactPolicy
    intent: Get a contact's resource policy
    question: What resource policy is attached to a contact or escalation plan?
  - id: PutContactPolicy
    intent: Attach a resource policy to a contact
    question: How do I share a contact or escalation plan with another account?
  - id: ListPageReceipts
    intent: List acknowledgements of an engagement
    question: Which contact channels have acknowledged an engagement?
  - id: ListPageResolutions
    intent: Trace the resolution path of an engagement
    question: Which escalation plan, schedule and contact did an engagement reach?
  phrasing_ops: 11
  slug: amazon-incident-manager-operations-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Incident Manager Page API from Amazon Incident Manager — 4 operation(s) for incident manager page.
  name: Amazon Incident Manager Incident Manager Page API
  phrasing_intents:
  - id: AcceptPage
    intent: Acknowledge an engagement page
    question: How do I acknowledge an incident page sent to a contact channel?
  - id: DescribePage
    intent: Get details of an engagement page
    question: What details are recorded for a single page engagement?
  - id: ListPagesByContact
    intent: List a contact's page engagements
    question: Which pages have been sent to a contact's channels?
  - id: ListPagesByEngagement
    intent: List pages from one engagement
    question: What pages were sent during a single engagement?
  phrasing_ops: 4
  slug: amazon-incident-manager-page-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Incident Manager Rotation API from Amazon Incident Manager — 5 operation(s) for incident manager rotation.
  name: Amazon Incident Manager Incident Manager Rotation API
  phrasing_intents:
  - id: CreateRotation
    intent: Create an on-call rotation
    question: How do I add a new rotation to an on-call schedule?
  - id: DeleteRotation
    intent: Delete an on-call rotation
    question: How do I remove a rotation from an on-call schedule?
  - id: GetRotation
    intent: Get an on-call rotation
    question: What contacts and recurrence does a rotation have?
  - id: ListRotations
    intent: List on-call rotations
    question: Which rotations are set up in my on-call schedule?
  - id: UpdateRotation
    intent: Update an on-call rotation
    question: How do I change the contacts in an existing rotation?
  phrasing_ops: 5
  slug: amazon-incident-manager-rotation-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Incident Manager Rotation Override API from Amazon Incident Manager — 4 operation(s) for incident manager rotation override.
  name: Amazon Incident Manager Incident Manager Rotation Override API
  phrasing_intents:
  - id: CreateRotationOverride
    intent: Override who is on call for a rotation
    question: How do I swap in a different engineer for a rotation override?
  - id: DeleteRotationOverride
    intent: Delete an override to a rotation
    question: How do I remove an override so the original rotation resumes?
  - id: GetRotationOverride
    intent: Get one override on a rotation
    question: What start and end times does a specific rotation override have?
  - id: ListRotationOverrides
    intent: List overrides on a rotation
    question: Which overrides are set on a rotation for a given time range?
  phrasing_ops: 4
  slug: amazon-incident-manager-rotation-override-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Create Replication Set API from Amazon Incident Manager — 1 operation(s) for create replication set.
  name: Amazon Incident Manager Create Replication Set API
  phrasing_intents:
  - id: CreateReplicationSet
    intent: Create an Incident Manager replication set
    question: How do I replicate my incident data to several AWS Regions?
  phrasing_ops: 1
  slug: amazon-incident-manager-create-replication-set-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Create Response Plan API from Amazon Incident Manager — 1 operation(s) for create response plan.
  name: Amazon Incident Manager Create Response Plan API
  phrasing_intents:
  - id: CreateResponsePlan
    intent: Create an incident response plan
    question: How do I automate the initial response to incidents with a response plan?
  phrasing_ops: 1
  slug: amazon-incident-manager-create-response-plan-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Create Timeline Event API from Amazon Incident Manager — 1 operation(s) for create timeline event.
  name: Amazon Incident Manager Create Timeline Event API
  phrasing_intents:
  - id: CreateTimelineEvent
    intent: Add a custom event to an incident timeline
    question: How do I mark a custom event on an incident's timeline?
  phrasing_ops: 1
  slug: amazon-incident-manager-create-timeline-event-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Delete Incident Record API from Amazon Incident Manager — 1 operation(s) for delete incident record.
  name: Amazon Incident Manager Delete Incident Record API
  phrasing_intents:
  - id: DeleteIncidentRecord
    intent: Delete an incident record
    question: How do I remove an incident record from Incident Manager?
  phrasing_ops: 1
  slug: amazon-incident-manager-delete-incident-record-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Delete Response Plan API from Amazon Incident Manager — 1 operation(s) for delete response plan.
  name: Amazon Incident Manager Delete Response Plan API
  phrasing_intents:
  - id: DeleteResponsePlan
    intent: Delete a response plan
    question: How do I stop alarms from creating incidents with a response plan?
  phrasing_ops: 1
  slug: amazon-incident-manager-delete-response-plan-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Delete Timeline Event API from Amazon Incident Manager — 1 operation(s) for delete timeline event.
  name: Amazon Incident Manager Delete Timeline Event API
  phrasing_intents:
  - id: DeleteTimelineEvent
    intent: Delete an incident timeline event
    question: How do I remove an event from an incident's timeline?
  phrasing_ops: 1
  slug: amazon-incident-manager-delete-timeline-event-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The List Incident Records API from Amazon Incident Manager — 1 operation(s) for list incident records.
  name: Amazon Incident Manager List Incident Records API
  phrasing_intents:
  - id: ListIncidentRecords
    intent: List incident records
    question: Which incident records exist in my account?
  phrasing_ops: 1
  slug: amazon-incident-manager-list-incident-records-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The List Related Items API from Amazon Incident Manager — 1 operation(s) for list related items.
  name: Amazon Incident Manager List Related Items API
  phrasing_intents:
  - id: ListRelatedItems
    intent: List items related to an incident
    question: Which related items are attached to an incident record?
  phrasing_ops: 1
  slug: amazon-incident-manager-list-related-items-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The List Replication Sets API from Amazon Incident Manager — 1 operation(s) for list replication sets.
  name: Amazon Incident Manager List Replication Sets API
  phrasing_intents:
  - id: ListReplicationSets
    intent: List replication sets
    question: Which replication sets are configured in my account?
  phrasing_ops: 1
  slug: amazon-incident-manager-list-replication-sets-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The List Response Plans API from Amazon Incident Manager — 1 operation(s) for list response plans.
  name: Amazon Incident Manager List Response Plans API
  phrasing_intents:
  - id: ListResponsePlans
    intent: List response plans
    question: Which incident response plans are configured in my account?
  phrasing_ops: 1
  slug: amazon-incident-manager-list-response-plans-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The List Timeline Events API from Amazon Incident Manager — 1 operation(s) for list timeline events.
  name: Amazon Incident Manager List Timeline Events API
  phrasing_intents:
  - id: ListTimelineEvents
    intent: List events on an incident's timeline
    question: What has happened on an incident so far, in order?
  phrasing_ops: 1
  slug: amazon-incident-manager-list-timeline-events-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Start Incident API from Amazon Incident Manager — 1 operation(s) for start incident.
  name: Amazon Incident Manager Start Incident API
  phrasing_intents:
  - id: StartIncident
    intent: Start an incident from an alarm or event
    question: How do I open an incident from a CloudWatch alarm?
  phrasing_ops: 1
  slug: amazon-incident-manager-start-incident-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Update Deletion Protection API from Amazon Incident Manager — 1 operation(s) for update deletion protection.
  name: Amazon Incident Manager Update Deletion Protection API
  phrasing_intents:
  - id: UpdateDeletionProtection
    intent: Turn deletion protection on or off for a replication set
    question: How do I prevent the last Region of a replication set from being deleted?
  phrasing_ops: 1
  slug: amazon-incident-manager-update-deletion-protection-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Update Incident Record API from Amazon Incident Manager — 1 operation(s) for update incident record.
  name: Amazon Incident Manager Update Incident Record API
  phrasing_intents:
  - id: UpdateIncidentRecord
    intent: Update an incident record
    question: How do I change the title or summary of an incident record?
  phrasing_ops: 1
  slug: amazon-incident-manager-update-incident-record-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Update Related Items API from Amazon Incident Manager — 1 operation(s) for update related items.
  name: Amazon Incident Manager Update Related Items API
  phrasing_intents:
  - id: UpdateRelatedItems
    intent: Add or remove related items on an incident
    question: How do I add a link to a runbook on an incident record?
  phrasing_ops: 1
  slug: amazon-incident-manager-update-related-items-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Update Replication Set API from Amazon Incident Manager — 1 operation(s) for update replication set.
  name: Amazon Incident Manager Update Replication Set API
  phrasing_intents:
  - id: UpdateReplicationSet
    intent: Add or remove Regions from a replication set
    question: How do I add a Region to my Incident Manager replication set?
  phrasing_ops: 1
  slug: amazon-incident-manager-update-replication-set-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Update Response Plan API from Amazon Incident Manager — 1 operation(s) for update response plan.
  name: Amazon Incident Manager Update Response Plan API
  phrasing_intents:
  - id: UpdateResponsePlan
    intent: Update a response plan
    question: Can I change the title and impact used for new incidents?
  phrasing_ops: 1
  slug: amazon-incident-manager-update-response-plan-api
- baseURL: https://ssm-incidents.amazonaws.com
  baseurl_source: declared
  description: The Update Timeline Event API from Amazon Incident Manager — 1 operation(s) for update timeline event.
  name: Amazon Incident Manager Update Timeline Event API
  phrasing_intents:
  - id: UpdateTimelineEvent
    intent: Update an incident timeline event
    question: Can I change the time or description of an incident timeline event?
  phrasing_ops: 1
  slug: amazon-incident-manager-update-timeline-event-api
artifact_total: 578
collections:
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet API
  slug: postman-amazon-incident-manager-createreplicationset-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet CreateResponsePlan API
  slug: postman-amazon-incident-manager-createresponseplan-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet CreateTimelineEvent API
  slug: postman-amazon-incident-manager-createtimelineevent-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet DeleteIncidentRecord API
  slug: postman-amazon-incident-manager-deleteincidentrecord-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet DeleteReplicationSet#arn API
  slug: postman-amazon-incident-manager-deletereplicationset-arn-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet DeleteResourcePolicy API
  slug: postman-amazon-incident-manager-deleteresourcepolicy-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet DeleteResponsePlan API
  slug: postman-amazon-incident-manager-deleteresponseplan-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet DeleteTimelineEvent API
  slug: postman-amazon-incident-manager-deletetimelineevent-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet GetIncidentRecord#arn API
  slug: postman-amazon-incident-manager-getincidentrecord-arn-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet GetReplicationSet#arn API
  slug: postman-amazon-incident-manager-getreplicationset-arn-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet GetResourcePolicies#resourceArn API
  slug: postman-amazon-incident-manager-getresourcepolicies-resourcearn-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet GetResponsePlan#arn API
  slug: postman-amazon-incident-manager-getresponseplan-arn-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet GetTimelineEvent#eventId&incidentRecordArn API
  slug: postman-amazon-incident-manager-gettimelineevent-eventid-incidentrecordarn-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet ListIncidentRecords API
  slug: postman-amazon-incident-manager-listincidentrecords-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet ListRelatedItems API
  slug: postman-amazon-incident-manager-listrelateditems-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet ListReplicationSets API
  slug: postman-amazon-incident-manager-listreplicationsets-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet ListResponsePlans API
  slug: postman-amazon-incident-manager-listresponseplans-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet ListTimelineEvents API
  slug: postman-amazon-incident-manager-listtimelineevents-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet PutResourcePolicy API
  slug: postman-amazon-incident-manager-putresourcepolicy-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet StartIncident API
  slug: postman-amazon-incident-manager-startincident-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet Tags API
  slug: postman-amazon-incident-manager-tags-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet UpdateDeletionProtection API
  slug: postman-amazon-incident-manager-updatedeletionprotection-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet UpdateIncidentRecord API
  slug: postman-amazon-incident-manager-updateincidentrecord-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet UpdateRelatedItems API
  slug: postman-amazon-incident-manager-updaterelateditems-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet UpdateReplicationSet API
  slug: postman-amazon-incident-manager-updatereplicationset-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet UpdateResponsePlan API
  slug: postman-amazon-incident-manager-updateresponseplan-api
- collection_type: postman
  name: AWS Systems Manager Incident Manager CreateReplicationSet UpdateTimelineEvent API
  slug: postman-amazon-incident-manager-updatetimelineevent-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet API
  slug: open-amazon-incident-manager-createreplicationset-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet CreateResponsePlan API
  slug: open-amazon-incident-manager-createresponseplan-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet CreateTimelineEvent API
  slug: open-amazon-incident-manager-createtimelineevent-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet DeleteIncidentRecord API
  slug: open-amazon-incident-manager-deleteincidentrecord-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet DeleteReplicationSet#arn API
  slug: open-amazon-incident-manager-deletereplicationset-arn-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet DeleteResourcePolicy API
  slug: open-amazon-incident-manager-deleteresourcepolicy-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet DeleteResponsePlan API
  slug: open-amazon-incident-manager-deleteresponseplan-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet DeleteTimelineEvent API
  slug: open-amazon-incident-manager-deletetimelineevent-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet GetIncidentRecord#arn API
  slug: open-amazon-incident-manager-getincidentrecord-arn-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet GetReplicationSet#arn API
  slug: open-amazon-incident-manager-getreplicationset-arn-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet GetResourcePolicies#resourceArn API
  slug: open-amazon-incident-manager-getresourcepolicies-resourcearn-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet GetResponsePlan#arn API
  slug: open-amazon-incident-manager-getresponseplan-arn-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet GetTimelineEvent#eventId&incidentRecordArn API
  slug: open-amazon-incident-manager-gettimelineevent-eventid-incidentrecordarn-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet ListIncidentRecords API
  slug: open-amazon-incident-manager-listincidentrecords-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet ListRelatedItems API
  slug: open-amazon-incident-manager-listrelateditems-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet ListReplicationSets API
  slug: open-amazon-incident-manager-listreplicationsets-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet ListResponsePlans API
  slug: open-amazon-incident-manager-listresponseplans-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet ListTimelineEvents API
  slug: open-amazon-incident-manager-listtimelineevents-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet PutResourcePolicy API
  slug: open-amazon-incident-manager-putresourcepolicy-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet StartIncident API
  slug: open-amazon-incident-manager-startincident-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet Tags API
  slug: open-amazon-incident-manager-tags-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet UpdateDeletionProtection API
  slug: open-amazon-incident-manager-updatedeletionprotection-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet UpdateIncidentRecord API
  slug: open-amazon-incident-manager-updateincidentrecord-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet UpdateRelatedItems API
  slug: open-amazon-incident-manager-updaterelateditems-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet UpdateReplicationSet API
  slug: open-amazon-incident-manager-updatereplicationset-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet UpdateResponsePlan API
  slug: open-amazon-incident-manager-updateresponseplan-api
- collection_type: open
  name: AWS Systems Manager Incident Manager CreateReplicationSet UpdateTimelineEvent API
  slug: open-amazon-incident-manager-updatetimelineevent-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-incident-manager/rules/amazon-incident-manager-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-incident-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-incident-manager/rules/amazon-incident-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-incident-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-incident-manager/rules/amazon-incident-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-incident-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-incident-manager/vocabulary/amazon-incident-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-incident-manager-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-incident-manager/data-model/amazon-incident-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-incident-manager-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-incident-manager/cli/amazon-incident-manager-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-incident-manager-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/incident-manager/latest/userguide/incident-manager-availability-change.html
- group: design
  href: https://artifacts.apis.io/amazon-incident-manager/lifecycle/amazon-incident-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-incident-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-incident-manager/errors/amazon-incident-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-incident-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-incident-manager/conformance/amazon-incident-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-incident-manager-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-incident-manager/llms/amazon-incident-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-incident-manager-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-incident-manager/well-known/amazon-incident-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-incident-manager-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-incident-manager/well-known/amazon-incident-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-incident-manager-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-incident-manager/hosts/amazon-incident-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-incident-manager-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-incident-manager/vendors/amazon-incident-manager-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-incident-manager-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-incident-manager/packages/amazon-incident-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-incident-manager-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-incident-manager/packages/amazon-incident-manager-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-incident-manager-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-incident-manager/plans/amazon-incident-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-incident-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-incident-manager/rate-limits/amazon-incident-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-incident-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-incident-manager/finops/amazon-incident-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-incident-manager-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-incident-manager/capabilities/amazon-incident-manager-capability-edges.yml
  title: Amazon Incident Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-incident-manager-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-incident-manager/overview
- group: agent
  href: https://artifacts.apis.io/amazon-incident-manager/agentic-access/amazon-incident-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-incident-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-incident-manager/security/amazon-incident-manager-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-incident-manager-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-incident-manager/security/amazon-incident-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-incident-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-incident-manager/security/amazon-incident-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-incident-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-incident-manager/authentication/amazon-incident-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-incident-manager-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/systems-manager/features/#Incident_Manager
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/systems-manager/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/incident-manager/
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
  url: https://aws.amazon.com/premiumsupport/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/systems-manager/incidents/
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
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-incident-manager/rules/amazon-incident-manager-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-incident-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-incident-manager/vocabulary/amazon-incident-manager-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-incident-manager-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-incident-manager/json-ld/amazon-incident-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-incident-manager-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-incident-manager/terms/amazon-incident-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-incident-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-incident-manager/privacy/amazon-incident-manager-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-incident-manager-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-incident-manager/compliance/amazon-incident-manager-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-incident-manager-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-incident-manager/eligibility/amazon-incident-manager-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-incident-manager-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-incident-manager/ai-preferences/amazon-incident-manager-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-incident-manager-ai-preferences.yml
created: '2026-03-16'
description: AWS Systems Manager Incident Manager is an incident management console designed to help users mitigate and recover from incidents affecting their AWS-hosted applications. It enables faster incident resolution by automating response plans and engaging responders across notification channels.
examples:
- key_count: 1
  name: Incident Manager Action Example
  slug: incident-manager-action-example
- key_count: 0
  name: Incident Manager Actions List Example
  slug: incident-manager-actions-list-example
- key_count: 2
  name: Incident Manager Add Region Action Example
  slug: incident-manager-add-region-action-example
- key_count: 2
  name: Incident Manager Attribute Value List Example
  slug: incident-manager-attribute-value-list-example
- key_count: 1
  name: Incident Manager Automation Execution Example
  slug: incident-manager-automation-execution-example
- key_count: 0
  name: Incident Manager Automation Execution Set Example
  slug: incident-manager-automation-execution-set-example
- key_count: 2
  name: Incident Manager Chat Channel Example
  slug: incident-manager-chat-channel-example
- key_count: 0
  name: Incident Manager Chatbot Sns Configuration Set Example
  slug: incident-manager-chatbot-sns-configuration-set-example
- key_count: 3
  name: Incident Manager Condition Example
  slug: incident-manager-condition-example
- key_count: 3
  name: Incident Manager Create Replication Set Input Example
  slug: incident-manager-create-replication-set-input-example
- key_count: 1
  name: Incident Manager Create Replication Set Output Example
  slug: incident-manager-create-replication-set-output-example
- key_count: 9
  name: Incident Manager Create Response Plan Input Example
  slug: incident-manager-create-response-plan-input-example
- key_count: 1
  name: Incident Manager Create Response Plan Output Example
  slug: incident-manager-create-response-plan-output-example
- key_count: 6
  name: Incident Manager Create Timeline Event Input Example
  slug: incident-manager-create-timeline-event-input-example
- key_count: 2
  name: Incident Manager Create Timeline Event Output Example
  slug: incident-manager-create-timeline-event-output-example
- key_count: 1
  name: Incident Manager Delete Incident Record Input Example
  slug: incident-manager-delete-incident-record-input-example
- key_count: 0
  name: Incident Manager Delete Incident Record Output Example
  slug: incident-manager-delete-incident-record-output-example
- key_count: 1
  name: Incident Manager Delete Region Action Example
  slug: incident-manager-delete-region-action-example
- key_count: 0
  name: Incident Manager Delete Replication Set Input Example
  slug: incident-manager-delete-replication-set-input-example
- key_count: 0
  name: Incident Manager Delete Replication Set Output Example
  slug: incident-manager-delete-replication-set-output-example
- key_count: 2
  name: Incident Manager Delete Resource Policy Input Example
  slug: incident-manager-delete-resource-policy-input-example
- key_count: 0
  name: Incident Manager Delete Resource Policy Output Example
  slug: incident-manager-delete-resource-policy-output-example
- key_count: 1
  name: Incident Manager Delete Response Plan Input Example
  slug: incident-manager-delete-response-plan-input-example
- key_count: 0
  name: Incident Manager Delete Response Plan Output Example
  slug: incident-manager-delete-response-plan-output-example
- key_count: 2
  name: Incident Manager Delete Timeline Event Input Example
  slug: incident-manager-delete-timeline-event-input-example
- key_count: 0
  name: Incident Manager Delete Timeline Event Output Example
  slug: incident-manager-delete-timeline-event-output-example
- key_count: 1
  name: Incident Manager Dynamic Ssm Parameter Value Example
  slug: incident-manager-dynamic-ssm-parameter-value-example
- key_count: 0
  name: Incident Manager Dynamic Ssm Parameters Example
  slug: incident-manager-dynamic-ssm-parameters-example
- key_count: 0
  name: Incident Manager Empty Chat Channel Example
  slug: incident-manager-empty-chat-channel-example
- key_count: 0
  name: Incident Manager Engagement Set Example
  slug: incident-manager-engagement-set-example
- key_count: 2
  name: Incident Manager Event Reference Example
  slug: incident-manager-event-reference-example
- key_count: 0
  name: Incident Manager Event Reference List Example
  slug: incident-manager-event-reference-list-example
- key_count: 6
  name: Incident Manager Event Summary Example
  slug: incident-manager-event-summary-example
- key_count: 0
  name: Incident Manager Event Summary List Example
  slug: incident-manager-event-summary-list-example
- key_count: 2
  name: Incident Manager Filter Example
  slug: incident-manager-filter-example
- key_count: 0
  name: Incident Manager Filter List Example
  slug: incident-manager-filter-list-example
- key_count: 0
  name: Incident Manager Get Incident Record Input Example
  slug: incident-manager-get-incident-record-input-example
- key_count: 1
  name: Incident Manager Get Incident Record Output Example
  slug: incident-manager-get-incident-record-output-example
- key_count: 0
  name: Incident Manager Get Replication Set Input Example
  slug: incident-manager-get-replication-set-input-example
- key_count: 1
  name: Incident Manager Get Replication Set Output Example
  slug: incident-manager-get-replication-set-output-example
- key_count: 2
  name: Incident Manager Get Resource Policies Input Example
  slug: incident-manager-get-resource-policies-input-example
- key_count: 2
  name: Incident Manager Get Resource Policies Output Example
  slug: incident-manager-get-resource-policies-output-example
- key_count: 0
  name: Incident Manager Get Response Plan Input Example
  slug: incident-manager-get-response-plan-input-example
- key_count: 8
  name: Incident Manager Get Response Plan Output Example
  slug: incident-manager-get-response-plan-output-example
- key_count: 0
  name: Incident Manager Get Timeline Event Input Example
  slug: incident-manager-get-timeline-event-input-example
- key_count: 1
  name: Incident Manager Get Timeline Event Output Example
  slug: incident-manager-get-timeline-event-output-example
- key_count: 14
  name: Incident Manager Incident Record Example
  slug: incident-manager-incident-record-example
- key_count: 4
  name: Incident Manager Incident Record Source Example
  slug: incident-manager-incident-record-source-example
- key_count: 7
  name: Incident Manager Incident Record Summary Example
  slug: incident-manager-incident-record-summary-example
- key_count: 0
  name: Incident Manager Incident Record Summary List Example
  slug: incident-manager-incident-record-summary-list-example
- key_count: 6
  name: Incident Manager Incident Template Example
  slug: incident-manager-incident-template-example
- key_count: 0
  name: Incident Manager Integer List Example
  slug: incident-manager-integer-list-example
- key_count: 1
  name: Incident Manager Integration Example
  slug: incident-manager-integration-example
- key_count: 0
  name: Incident Manager Integrations Example
  slug: incident-manager-integrations-example
- key_count: 2
  name: Incident Manager Item Identifier Example
  slug: incident-manager-item-identifier-example
- key_count: 4
  name: Incident Manager Item Value Example
  slug: incident-manager-item-value-example
- key_count: 3
  name: Incident Manager List Incident Records Input Example
  slug: incident-manager-list-incident-records-input-example
- key_count: 2
  name: Incident Manager List Incident Records Output Example
  slug: incident-manager-list-incident-records-output-example
- key_count: 3
  name: Incident Manager List Related Items Input Example
  slug: incident-manager-list-related-items-input-example
- key_count: 2
  name: Incident Manager List Related Items Output Example
  slug: incident-manager-list-related-items-output-example
- key_count: 2
  name: Incident Manager List Replication Sets Input Example
  slug: incident-manager-list-replication-sets-input-example
- key_count: 2
  name: Incident Manager List Replication Sets Output Example
  slug: incident-manager-list-replication-sets-output-example
- key_count: 2
  name: Incident Manager List Response Plans Input Example
  slug: incident-manager-list-response-plans-input-example
- key_count: 2
  name: Incident Manager List Response Plans Output Example
  slug: incident-manager-list-response-plans-output-example
- key_count: 0
  name: Incident Manager List Tags For Resource Request Example
  slug: incident-manager-list-tags-for-resource-request-example
- key_count: 1
  name: Incident Manager List Tags For Resource Response Example
  slug: incident-manager-list-tags-for-resource-response-example
- key_count: 6
  name: Incident Manager List Timeline Events Input Example
  slug: incident-manager-list-timeline-events-input-example
- key_count: 2
  name: Incident Manager List Timeline Events Output Example
  slug: incident-manager-list-timeline-events-output-example
- key_count: 1
  name: Incident Manager Notification Target Item Example
  slug: incident-manager-notification-target-item-example
- key_count: 0
  name: Incident Manager Notification Target Set Example
  slug: incident-manager-notification-target-set-example
- key_count: 3
  name: Incident Manager Pager Duty Configuration Example
  slug: incident-manager-pager-duty-configuration-example
- key_count: 1
  name: Incident Manager Pager Duty Incident Configuration Example
  slug: incident-manager-pager-duty-incident-configuration-example
- key_count: 3
  name: Incident Manager Pager Duty Incident Detail Example
  slug: incident-manager-pager-duty-incident-detail-example
- key_count: 2
  name: Incident Manager Put Resource Policy Input Example
  slug: incident-manager-put-resource-policy-input-example
- key_count: 1
  name: Incident Manager Put Resource Policy Output Example
  slug: incident-manager-put-resource-policy-output-example
- key_count: 4
  name: Incident Manager Region Info Example
  slug: incident-manager-region-info-example
- key_count: 0
  name: Incident Manager Region Info Map Example
  slug: incident-manager-region-info-map-example
- key_count: 0
  name: Incident Manager Region Map Input Example
  slug: incident-manager-region-map-input-example
- key_count: 1
  name: Incident Manager Region Map Input Value Example
  slug: incident-manager-region-map-input-value-example
- key_count: 3
  name: Incident Manager Related Item Example
  slug: incident-manager-related-item-example
- key_count: 0
  name: Incident Manager Related Item List Example
  slug: incident-manager-related-item-list-example
- key_count: 2
  name: Incident Manager Related Items Update Example
  slug: incident-manager-related-items-update-example
- key_count: 0
  name: Incident Manager Replication Set Arn List Example
  slug: incident-manager-replication-set-arn-list-example
- key_count: 8
  name: Incident Manager Replication Set Example
  slug: incident-manager-replication-set-example
- key_count: 3
  name: Incident Manager Resource Policy Example
  slug: incident-manager-resource-policy-example
- key_count: 0
  name: Incident Manager Resource Policy List Example
  slug: incident-manager-resource-policy-list-example
- key_count: 3
  name: Incident Manager Response Plan Summary Example
  slug: incident-manager-response-plan-summary-example
- key_count: 0
  name: Incident Manager Response Plan Summary List Example
  slug: incident-manager-response-plan-summary-list-example
- key_count: 6
  name: Incident Manager Ssm Automation Example
  slug: incident-manager-ssm-automation-example
- key_count: 0
  name: Incident Manager Ssm Parameter Values Example
  slug: incident-manager-ssm-parameter-values-example
- key_count: 0
  name: Incident Manager Ssm Parameters Example
  slug: incident-manager-ssm-parameters-example
- key_count: 6
  name: Incident Manager Start Incident Input Example
  slug: incident-manager-start-incident-input-example
- key_count: 1
  name: Incident Manager Start Incident Output Example
  slug: incident-manager-start-incident-output-example
- key_count: 0
  name: Incident Manager String List Example
  slug: incident-manager-string-list-example
- key_count: 0
  name: Incident Manager Tag Key List Example
  slug: incident-manager-tag-key-list-example
- key_count: 0
  name: Incident Manager Tag Map Example
  slug: incident-manager-tag-map-example
- key_count: 0
  name: Incident Manager Tag Map Update Example
  slug: incident-manager-tag-map-update-example
- key_count: 1
  name: Incident Manager Tag Resource Request Example
  slug: incident-manager-tag-resource-request-example
- key_count: 0
  name: Incident Manager Tag Resource Response Example
  slug: incident-manager-tag-resource-response-example
- key_count: 7
  name: Incident Manager Timeline Event Example
  slug: incident-manager-timeline-event-example
- key_count: 4
  name: Incident Manager Trigger Details Example
  slug: incident-manager-trigger-details-example
- key_count: 0
  name: Incident Manager Untag Resource Request Example
  slug: incident-manager-untag-resource-request-example
- key_count: 0
  name: Incident Manager Untag Resource Response Example
  slug: incident-manager-untag-resource-response-example
- key_count: 3
  name: Incident Manager Update Deletion Protection Input Example
  slug: incident-manager-update-deletion-protection-input-example
- key_count: 0
  name: Incident Manager Update Deletion Protection Output Example
  slug: incident-manager-update-deletion-protection-output-example
- key_count: 8
  name: Incident Manager Update Incident Record Input Example
  slug: incident-manager-update-incident-record-input-example
- key_count: 0
  name: Incident Manager Update Incident Record Output Example
  slug: incident-manager-update-incident-record-output-example
- key_count: 3
  name: Incident Manager Update Related Items Input Example
  slug: incident-manager-update-related-items-input-example
- key_count: 0
  name: Incident Manager Update Related Items Output Example
  slug: incident-manager-update-related-items-output-example
- key_count: 2
  name: Incident Manager Update Replication Set Action Example
  slug: incident-manager-update-replication-set-action-example
- key_count: 0
  name: Incident Manager Update Replication Set Input Actions List Example
  slug: incident-manager-update-replication-set-input-actions-list-example
- key_count: 3
  name: Incident Manager Update Replication Set Input Example
  slug: incident-manager-update-replication-set-input-example
- key_count: 0
  name: Incident Manager Update Replication Set Output Example
  slug: incident-manager-update-replication-set-output-example
- key_count: 13
  name: Incident Manager Update Response Plan Input Example
  slug: incident-manager-update-response-plan-input-example
- key_count: 0
  name: Incident Manager Update Response Plan Output Example
  slug: incident-manager-update-response-plan-output-example
- key_count: 7
  name: Incident Manager Update Timeline Event Input Example
  slug: incident-manager-update-timeline-event-input-example
- key_count: 0
  name: Incident Manager Update Timeline Event Output Example
  slug: incident-manager-update-timeline-event-output-example
features:
- description: Create response plans that automatically engage responders and execute runbooks when incidents occur.
  name: Automated Response Plans
- description: Track incident status, severity, and timeline in real time from a centralized console.
  name: Incident Tracking
- description: Notify responders via SMS, email, voice, and PagerDuty through contact channels.
  name: Multi-Channel Notifications
- description: Automatically run Systems Manager Automation runbooks as part of incident response.
  name: Runbook Automation
- description: Generate analysis reports with timeline events to identify root causes and improve future response.
  name: Post-Incident Analysis
- description: Replicate incident data across multiple AWS regions for global incident management.
  name: Multi-Region Replication
finops:
- has_sources: true
  method: derived
  name: Amazon Incident Manager Finops
  primary_unit: response plan
  service_category: ''
  slug: amazon-incident-manager-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-incident-manager.png
integrations:
- description: Trigger incident response plans automatically from CloudWatch alarms.
  name: Amazon CloudWatch
- description: Run automation runbooks as part of incident response workflows.
  name: AWS Systems Manager Automation
- description: Integrate with PagerDuty for on-call management and notification.
  name: PagerDuty
- description: Receive incident notifications and updates in Slack or Microsoft Teams.
  name: AWS Chatbot
json_schemas:
- name: AcceptPageRequest
  property_count: 6
  slug: amazon-incident-manager-accept-page-request
- name: BatchGetIncidentFindingsOutput
  property_count: 2
  slug: amazon-incident-manager-batch-get-incident-findings-output
- name: CreateContactChannelRequest
  property_count: 6
  slug: amazon-incident-manager-create-contact-channel-request
- name: CreateContactRequest
  property_count: 6
  slug: amazon-incident-manager-create-contact-request
- name: CreateReplicationSetInput
  property_count: 3
  slug: amazon-incident-manager-create-replication-set-input
- name: CreateReplicationSetOutput
  property_count: 1
  slug: amazon-incident-manager-create-replication-set-output
- name: CreateResponsePlanInput
  property_count: 9
  slug: amazon-incident-manager-create-response-plan-input
- name: CreateResponsePlanOutput
  property_count: 1
  slug: amazon-incident-manager-create-response-plan-output
- name: CreateRotationOverrideRequest
  property_count: 5
  slug: amazon-incident-manager-create-rotation-override-request
- name: CreateRotationRequest
  property_count: 7
  slug: amazon-incident-manager-create-rotation-request
- name: CreateTimelineEventInput
  property_count: 6
  slug: amazon-incident-manager-create-timeline-event-input
- name: CreateTimelineEventOutput
  property_count: 2
  slug: amazon-incident-manager-create-timeline-event-output
- name: DeleteIncidentRecordInput
  property_count: 1
  slug: amazon-incident-manager-delete-incident-record-input
- name: DeleteIncidentRecordOutput
  property_count: 0
  slug: amazon-incident-manager-delete-incident-record-output
- name: DeleteReplicationSetInput
  property_count: 1
  slug: amazon-incident-manager-delete-replication-set-input
- name: DeleteReplicationSetOutput
  property_count: 0
  slug: amazon-incident-manager-delete-replication-set-output
- name: DeleteResourcePolicyInput
  property_count: 2
  slug: amazon-incident-manager-delete-resource-policy-input
- name: DeleteResourcePolicyOutput
  property_count: 0
  slug: amazon-incident-manager-delete-resource-policy-output
- name: DeleteResponsePlanInput
  property_count: 1
  slug: amazon-incident-manager-delete-response-plan-input
- name: DeleteResponsePlanOutput
  property_count: 0
  slug: amazon-incident-manager-delete-response-plan-output
- name: DeleteRotationOverrideRequest
  property_count: 2
  slug: amazon-incident-manager-delete-rotation-override-request
- name: DeleteTimelineEventInput
  property_count: 2
  slug: amazon-incident-manager-delete-timeline-event-input
- name: DeleteTimelineEventOutput
  property_count: 0
  slug: amazon-incident-manager-delete-timeline-event-output
- name: DescribeEngagementRequest
  property_count: 1
  slug: amazon-incident-manager-describe-engagement-request
- name: DescribeEngagementResult
  property_count: 10
  slug: amazon-incident-manager-describe-engagement-result
- name: DescribePageResult
  property_count: 12
  slug: amazon-incident-manager-describe-page-result
- name: GetContactChannelRequest
  property_count: 1
  slug: amazon-incident-manager-get-contact-channel-request
- name: GetContactChannelResult
  property_count: 6
  slug: amazon-incident-manager-get-contact-channel-result
- name: GetContactResult
  property_count: 5
  slug: amazon-incident-manager-get-contact-result
- name: GetIncidentRecordInput
  property_count: 1
  slug: amazon-incident-manager-get-incident-record-input
- name: GetIncidentRecordOutput
  property_count: 1
  slug: amazon-incident-manager-get-incident-record-output
- name: GetReplicationSetInput
  property_count: 1
  slug: amazon-incident-manager-get-replication-set-input
- name: GetReplicationSetOutput
  property_count: 1
  slug: amazon-incident-manager-get-replication-set-output
- name: GetResourcePoliciesInput
  property_count: 3
  slug: amazon-incident-manager-get-resource-policies-input
- name: GetResourcePoliciesOutput
  property_count: 2
  slug: amazon-incident-manager-get-resource-policies-output
- name: GetResponsePlanInput
  property_count: 1
  slug: amazon-incident-manager-get-response-plan-input
- name: GetResponsePlanOutput
  property_count: 8
  slug: amazon-incident-manager-get-response-plan-output
- name: GetRotationOverrideRequest
  property_count: 2
  slug: amazon-incident-manager-get-rotation-override-request
- name: GetRotationOverrideResult
  property_count: 6
  slug: amazon-incident-manager-get-rotation-override-result
- name: GetRotationRequest
  property_count: 1
  slug: amazon-incident-manager-get-rotation-request
- name: GetRotationResult
  property_count: 6
  slug: amazon-incident-manager-get-rotation-result
- name: GetTimelineEventInput
  property_count: 2
  slug: amazon-incident-manager-get-timeline-event-input
- name: GetTimelineEventOutput
  property_count: 1
  slug: amazon-incident-manager-get-timeline-event-output
- name: ListContactChannelsRequest
  property_count: 3
  slug: amazon-incident-manager-list-contact-channels-request
- name: ListContactChannelsResult
  property_count: 2
  slug: amazon-incident-manager-list-contact-channels-result
- name: ListEngagementsRequest
  property_count: 4
  slug: amazon-incident-manager-list-engagements-request
- name: ListEngagementsResult
  property_count: 2
  slug: amazon-incident-manager-list-engagements-result
- name: ListIncidentFindingsInput
  property_count: 3
  slug: amazon-incident-manager-list-incident-findings-input
- name: ListIncidentFindingsOutput
  property_count: 2
  slug: amazon-incident-manager-list-incident-findings-output
- name: ListIncidentRecordsInput
  property_count: 3
  slug: amazon-incident-manager-list-incident-records-input
- name: ListIncidentRecordsOutput
  property_count: 2
  slug: amazon-incident-manager-list-incident-records-output
- name: ListPageReceiptsRequest
  property_count: 3
  slug: amazon-incident-manager-list-page-receipts-request
- name: ListPagesByContactRequest
  property_count: 3
  slug: amazon-incident-manager-list-pages-by-contact-request
- name: ListPagesByContactResult
  property_count: 2
  slug: amazon-incident-manager-list-pages-by-contact-result
- name: ListPagesByEngagementRequest
  property_count: 3
  slug: amazon-incident-manager-list-pages-by-engagement-request
- name: ListPagesByEngagementResult
  property_count: 2
  slug: amazon-incident-manager-list-pages-by-engagement-result
- name: ListPreviewRotationShiftsRequest
  property_count: 9
  slug: amazon-incident-manager-list-preview-rotation-shifts-request
- name: ListRelatedItemsInput
  property_count: 3
  slug: amazon-incident-manager-list-related-items-input
- name: ListRelatedItemsOutput
  property_count: 2
  slug: amazon-incident-manager-list-related-items-output
- name: ListReplicationSetsInput
  property_count: 2
  slug: amazon-incident-manager-list-replication-sets-input
- name: ListReplicationSetsOutput
  property_count: 2
  slug: amazon-incident-manager-list-replication-sets-output
- name: ListResponsePlansInput
  property_count: 2
  slug: amazon-incident-manager-list-response-plans-input
- name: ListResponsePlansOutput
  property_count: 2
  slug: amazon-incident-manager-list-response-plans-output
- name: ListRotationOverridesRequest
  property_count: 5
  slug: amazon-incident-manager-list-rotation-overrides-request
- name: ListRotationOverridesResult
  property_count: 2
  slug: amazon-incident-manager-list-rotation-overrides-result
- name: ListRotationShiftsRequest
  property_count: 5
  slug: amazon-incident-manager-list-rotation-shifts-request
- name: ListRotationsRequest
  property_count: 3
  slug: amazon-incident-manager-list-rotations-request
- name: ListRotationsResult
  property_count: 2
  slug: amazon-incident-manager-list-rotations-result
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-incident-manager-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-incident-manager-list-tags-for-resource-response
- name: ListTagsForResourceResult
  property_count: 1
  slug: amazon-incident-manager-list-tags-for-resource-result
- name: ListTimelineEventsInput
  property_count: 6
  slug: amazon-incident-manager-list-timeline-events-input
- name: ListTimelineEventsOutput
  property_count: 2
  slug: amazon-incident-manager-list-timeline-events-output
- name: PutResourcePolicyInput
  property_count: 2
  slug: amazon-incident-manager-put-resource-policy-input
- name: PutResourcePolicyOutput
  property_count: 1
  slug: amazon-incident-manager-put-resource-policy-output
- name: SsmContactsListTagsForResourceRequest
  property_count: 1
  slug: amazon-incident-manager-ssm-contacts-list-tags-for-resource-request
- name: StartEngagementRequest
  property_count: 8
  slug: amazon-incident-manager-start-engagement-request
- name: StartIncidentInput
  property_count: 6
  slug: amazon-incident-manager-start-incident-input
- name: StartIncidentOutput
  property_count: 1
  slug: amazon-incident-manager-start-incident-output
- name: StopEngagementRequest
  property_count: 2
  slug: amazon-incident-manager-stop-engagement-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-incident-manager-tag-resource-request
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-incident-manager-untag-resource-request
- name: UpdateContactChannelRequest
  property_count: 3
  slug: amazon-incident-manager-update-contact-channel-request
- name: UpdateDeletionProtectionInput
  property_count: 3
  slug: amazon-incident-manager-update-deletion-protection-input
- name: UpdateDeletionProtectionOutput
  property_count: 0
  slug: amazon-incident-manager-update-deletion-protection-output
- name: UpdateIncidentRecordInput
  property_count: 8
  slug: amazon-incident-manager-update-incident-record-input
- name: UpdateIncidentRecordOutput
  property_count: 0
  slug: amazon-incident-manager-update-incident-record-output
- name: UpdateRelatedItemsInput
  property_count: 3
  slug: amazon-incident-manager-update-related-items-input
- name: UpdateRelatedItemsOutput
  property_count: 0
  slug: amazon-incident-manager-update-related-items-output
- name: UpdateReplicationSetInput
  property_count: 3
  slug: amazon-incident-manager-update-replication-set-input
- name: UpdateReplicationSetOutput
  property_count: 0
  slug: amazon-incident-manager-update-replication-set-output
- name: UpdateResponsePlanInput
  property_count: 13
  slug: amazon-incident-manager-update-response-plan-input
- name: UpdateResponsePlanOutput
  property_count: 0
  slug: amazon-incident-manager-update-response-plan-output
- name: UpdateRotationRequest
  property_count: 5
  slug: amazon-incident-manager-update-rotation-request
- name: UpdateTimelineEventInput
  property_count: 7
  slug: amazon-incident-manager-update-timeline-event-input
- name: UpdateTimelineEventOutput
  property_count: 0
  slug: amazon-incident-manager-update-timeline-event-output
- name: Action
  property_count: 1
  slug: incident-manager-action
- name: ActionsList
  property_count: 0
  slug: incident-manager-actions-list
- name: AddRegionAction
  property_count: 2
  slug: incident-manager-add-region-action
- name: AttributeValueList
  property_count: 2
  slug: incident-manager-attribute-value-list
- name: AutomationExecution
  property_count: 1
  slug: incident-manager-automation-execution
- name: AutomationExecutionSet
  property_count: 0
  slug: incident-manager-automation-execution-set
- name: ChatChannel
  property_count: 2
  slug: incident-manager-chat-channel
- name: ChatbotSnsConfigurationSet
  property_count: 0
  slug: incident-manager-chatbot-sns-configuration-set
- name: Condition
  property_count: 3
  slug: incident-manager-condition
- name: CreateReplicationSetInput
  property_count: 3
  slug: incident-manager-create-replication-set-input
- name: CreateReplicationSetOutput
  property_count: 1
  slug: incident-manager-create-replication-set-output
- name: CreateResponsePlanInput
  property_count: 9
  slug: incident-manager-create-response-plan-input
- name: CreateResponsePlanOutput
  property_count: 1
  slug: incident-manager-create-response-plan-output
- name: CreateTimelineEventInput
  property_count: 6
  slug: incident-manager-create-timeline-event-input
- name: CreateTimelineEventOutput
  property_count: 2
  slug: incident-manager-create-timeline-event-output
- name: DeleteIncidentRecordInput
  property_count: 1
  slug: incident-manager-delete-incident-record-input
- name: DeleteIncidentRecordOutput
  property_count: 0
  slug: incident-manager-delete-incident-record-output
- name: DeleteRegionAction
  property_count: 1
  slug: incident-manager-delete-region-action
- name: DeleteReplicationSetInput
  property_count: 0
  slug: incident-manager-delete-replication-set-input
- name: DeleteReplicationSetOutput
  property_count: 0
  slug: incident-manager-delete-replication-set-output
- name: DeleteResourcePolicyInput
  property_count: 2
  slug: incident-manager-delete-resource-policy-input
- name: DeleteResourcePolicyOutput
  property_count: 0
  slug: incident-manager-delete-resource-policy-output
- name: DeleteResponsePlanInput
  property_count: 1
  slug: incident-manager-delete-response-plan-input
- name: DeleteResponsePlanOutput
  property_count: 0
  slug: incident-manager-delete-response-plan-output
- name: DeleteTimelineEventInput
  property_count: 2
  slug: incident-manager-delete-timeline-event-input
- name: DeleteTimelineEventOutput
  property_count: 0
  slug: incident-manager-delete-timeline-event-output
- name: DynamicSsmParameterValue
  property_count: 1
  slug: incident-manager-dynamic-ssm-parameter-value
- name: DynamicSsmParameters
  property_count: 0
  slug: incident-manager-dynamic-ssm-parameters
- name: EmptyChatChannel
  property_count: 0
  slug: incident-manager-empty-chat-channel
- name: EngagementSet
  property_count: 0
  slug: incident-manager-engagement-set
- name: EventReferenceList
  property_count: 0
  slug: incident-manager-event-reference-list
- name: EventReference
  property_count: 2
  slug: incident-manager-event-reference
- name: EventSummaryList
  property_count: 0
  slug: incident-manager-event-summary-list
- name: EventSummary
  property_count: 6
  slug: incident-manager-event-summary
- name: FilterList
  property_count: 0
  slug: incident-manager-filter-list
- name: Filter
  property_count: 2
  slug: incident-manager-filter
- name: GetIncidentRecordInput
  property_count: 0
  slug: incident-manager-get-incident-record-input
- name: GetIncidentRecordOutput
  property_count: 1
  slug: incident-manager-get-incident-record-output
- name: GetReplicationSetInput
  property_count: 0
  slug: incident-manager-get-replication-set-input
- name: GetReplicationSetOutput
  property_count: 1
  slug: incident-manager-get-replication-set-output
- name: GetResourcePoliciesInput
  property_count: 2
  slug: incident-manager-get-resource-policies-input
- name: GetResourcePoliciesOutput
  property_count: 2
  slug: incident-manager-get-resource-policies-output
- name: GetResponsePlanInput
  property_count: 0
  slug: incident-manager-get-response-plan-input
- name: GetResponsePlanOutput
  property_count: 8
  slug: incident-manager-get-response-plan-output
- name: GetTimelineEventInput
  property_count: 0
  slug: incident-manager-get-timeline-event-input
- name: GetTimelineEventOutput
  property_count: 1
  slug: incident-manager-get-timeline-event-output
- name: IncidentRecord
  property_count: 14
  slug: incident-manager-incident-record
- name: IncidentRecordSource
  property_count: 4
  slug: incident-manager-incident-record-source
- name: IncidentRecordStatus
  property_count: 0
  slug: incident-manager-incident-record-status
- name: IncidentRecordSummaryList
  property_count: 0
  slug: incident-manager-incident-record-summary-list
- name: IncidentRecordSummary
  property_count: 7
  slug: incident-manager-incident-record-summary
- name: IncidentTemplate
  property_count: 6
  slug: incident-manager-incident-template
- name: IntegerList
  property_count: 0
  slug: incident-manager-integer-list
- name: Integration
  property_count: 1
  slug: incident-manager-integration
- name: Integrations
  property_count: 0
  slug: incident-manager-integrations
- name: ItemIdentifier
  property_count: 2
  slug: incident-manager-item-identifier
- name: ItemType
  property_count: 0
  slug: incident-manager-item-type
- name: ItemValue
  property_count: 4
  slug: incident-manager-item-value
- name: ListIncidentRecordsInput
  property_count: 3
  slug: incident-manager-list-incident-records-input
- name: ListIncidentRecordsOutput
  property_count: 2
  slug: incident-manager-list-incident-records-output
- name: ListRelatedItemsInput
  property_count: 3
  slug: incident-manager-list-related-items-input
- name: ListRelatedItemsOutput
  property_count: 2
  slug: incident-manager-list-related-items-output
- name: ListReplicationSetsInput
  property_count: 2
  slug: incident-manager-list-replication-sets-input
- name: ListReplicationSetsOutput
  property_count: 2
  slug: incident-manager-list-replication-sets-output
- name: ListResponsePlansInput
  property_count: 2
  slug: incident-manager-list-response-plans-input
- name: ListResponsePlansOutput
  property_count: 2
  slug: incident-manager-list-response-plans-output
- name: ListTagsForResourceRequest
  property_count: 0
  slug: incident-manager-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: incident-manager-list-tags-for-resource-response
- name: ListTimelineEventsInput
  property_count: 6
  slug: incident-manager-list-timeline-events-input
- name: ListTimelineEventsOutput
  property_count: 2
  slug: incident-manager-list-timeline-events-output
- name: NotificationTargetItem
  property_count: 1
  slug: incident-manager-notification-target-item
- name: NotificationTargetSet
  property_count: 0
  slug: incident-manager-notification-target-set
- name: PagerDutyConfiguration
  property_count: 3
  slug: incident-manager-pager-duty-configuration
- name: PagerDutyIncidentConfiguration
  property_count: 1
  slug: incident-manager-pager-duty-incident-configuration
- name: PagerDutyIncidentDetail
  property_count: 3
  slug: incident-manager-pager-duty-incident-detail
- name: PutResourcePolicyInput
  property_count: 2
  slug: incident-manager-put-resource-policy-input
- name: PutResourcePolicyOutput
  property_count: 1
  slug: incident-manager-put-resource-policy-output
- name: RegionInfoMap
  property_count: 0
  slug: incident-manager-region-info-map
- name: RegionInfo
  property_count: 4
  slug: incident-manager-region-info
- name: RegionMapInput
  property_count: 0
  slug: incident-manager-region-map-input
- name: RegionMapInputValue
  property_count: 1
  slug: incident-manager-region-map-input-value
- name: RegionStatus
  property_count: 0
  slug: incident-manager-region-status
- name: RelatedItemList
  property_count: 0
  slug: incident-manager-related-item-list
- name: RelatedItem
  property_count: 3
  slug: incident-manager-related-item
- name: RelatedItemsUpdate
  property_count: 2
  slug: incident-manager-related-items-update
- name: ReplicationSetArnList
  property_count: 0
  slug: incident-manager-replication-set-arn-list
- name: ReplicationSet
  property_count: 8
  slug: incident-manager-replication-set
- name: ReplicationSetStatus
  property_count: 0
  slug: incident-manager-replication-set-status
- name: ResourcePolicyList
  property_count: 0
  slug: incident-manager-resource-policy-list
- name: ResourcePolicy
  property_count: 3
  slug: incident-manager-resource-policy
- name: ResponsePlanSummaryList
  property_count: 0
  slug: incident-manager-response-plan-summary-list
- name: ResponsePlanSummary
  property_count: 3
  slug: incident-manager-response-plan-summary
- name: SortOrder
  property_count: 0
  slug: incident-manager-sort-order
- name: SsmAutomation
  property_count: 6
  slug: incident-manager-ssm-automation
- name: SsmParameterValues
  property_count: 0
  slug: incident-manager-ssm-parameter-values
- name: SsmParameters
  property_count: 0
  slug: incident-manager-ssm-parameters
- name: SsmTargetAccount
  property_count: 0
  slug: incident-manager-ssm-target-account
- name: StartIncidentInput
  property_count: 6
  slug: incident-manager-start-incident-input
- name: StartIncidentOutput
  property_count: 1
  slug: incident-manager-start-incident-output
- name: StringList
  property_count: 0
  slug: incident-manager-string-list
- name: TagKeyList
  property_count: 0
  slug: incident-manager-tag-key-list
- name: TagMap
  property_count: 0
  slug: incident-manager-tag-map
- name: TagMapUpdate
  property_count: 0
  slug: incident-manager-tag-map-update
- name: TagResourceRequest
  property_count: 1
  slug: incident-manager-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: incident-manager-tag-resource-response
- name: TimelineEvent
  property_count: 7
  slug: incident-manager-timeline-event
- name: TimelineEventSort
  property_count: 0
  slug: incident-manager-timeline-event-sort
- name: TriggerDetails
  property_count: 4
  slug: incident-manager-trigger-details
- name: UntagResourceRequest
  property_count: 0
  slug: incident-manager-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: incident-manager-untag-resource-response
- name: UpdateDeletionProtectionInput
  property_count: 3
  slug: incident-manager-update-deletion-protection-input
- name: UpdateDeletionProtectionOutput
  property_count: 0
  slug: incident-manager-update-deletion-protection-output
- name: UpdateIncidentRecordInput
  property_count: 8
  slug: incident-manager-update-incident-record-input
- name: UpdateIncidentRecordOutput
  property_count: 0
  slug: incident-manager-update-incident-record-output
- name: UpdateRelatedItemsInput
  property_count: 3
  slug: incident-manager-update-related-items-input
- name: UpdateRelatedItemsOutput
  property_count: 0
  slug: incident-manager-update-related-items-output
- name: UpdateReplicationSetAction
  property_count: 2
  slug: incident-manager-update-replication-set-action
- name: UpdateReplicationSetInputActionsList
  property_count: 0
  slug: incident-manager-update-replication-set-input-actions-list
- name: UpdateReplicationSetInput
  property_count: 3
  slug: incident-manager-update-replication-set-input
- name: UpdateReplicationSetOutput
  property_count: 0
  slug: incident-manager-update-replication-set-output
- name: UpdateResponsePlanInput
  property_count: 13
  slug: incident-manager-update-response-plan-input
- name: UpdateResponsePlanOutput
  property_count: 0
  slug: incident-manager-update-response-plan-output
- name: UpdateTimelineEventInput
  property_count: 7
  slug: incident-manager-update-timeline-event-input
- name: UpdateTimelineEventOutput
  property_count: 0
  slug: incident-manager-update-timeline-event-output
- name: VariableType
  property_count: 0
  slug: incident-manager-variable-type
json_structures:
- name: Incident Manager Action Structure
  property_count: 1
  slug: incident-manager-action-structure
- name: Incident Manager Actions List Structure
  property_count: 0
  slug: incident-manager-actions-list-structure
- name: Incident Manager Add Region Action Structure
  property_count: 2
  slug: incident-manager-add-region-action-structure
- name: Incident Manager Attribute Value List Structure
  property_count: 2
  slug: incident-manager-attribute-value-list-structure
- name: Incident Manager Automation Execution Set Structure
  property_count: 0
  slug: incident-manager-automation-execution-set-structure
- name: Incident Manager Automation Execution Structure
  property_count: 1
  slug: incident-manager-automation-execution-structure
- name: Incident Manager Chat Channel Structure
  property_count: 2
  slug: incident-manager-chat-channel-structure
- name: Incident Manager Chatbot Sns Configuration Set Structure
  property_count: 0
  slug: incident-manager-chatbot-sns-configuration-set-structure
- name: Incident Manager Condition Structure
  property_count: 3
  slug: incident-manager-condition-structure
- name: Incident Manager Create Replication Set Input Structure
  property_count: 3
  slug: incident-manager-create-replication-set-input-structure
- name: Incident Manager Create Replication Set Output Structure
  property_count: 1
  slug: incident-manager-create-replication-set-output-structure
- name: Incident Manager Create Response Plan Input Structure
  property_count: 9
  slug: incident-manager-create-response-plan-input-structure
- name: Incident Manager Create Response Plan Output Structure
  property_count: 1
  slug: incident-manager-create-response-plan-output-structure
- name: Incident Manager Create Timeline Event Input Structure
  property_count: 6
  slug: incident-manager-create-timeline-event-input-structure
- name: Incident Manager Create Timeline Event Output Structure
  property_count: 2
  slug: incident-manager-create-timeline-event-output-structure
- name: Incident Manager Delete Incident Record Input Structure
  property_count: 1
  slug: incident-manager-delete-incident-record-input-structure
- name: Incident Manager Delete Incident Record Output Structure
  property_count: 0
  slug: incident-manager-delete-incident-record-output-structure
- name: Incident Manager Delete Region Action Structure
  property_count: 1
  slug: incident-manager-delete-region-action-structure
- name: Incident Manager Delete Replication Set Input Structure
  property_count: 0
  slug: incident-manager-delete-replication-set-input-structure
- name: Incident Manager Delete Replication Set Output Structure
  property_count: 0
  slug: incident-manager-delete-replication-set-output-structure
- name: Incident Manager Delete Resource Policy Input Structure
  property_count: 2
  slug: incident-manager-delete-resource-policy-input-structure
- name: Incident Manager Delete Resource Policy Output Structure
  property_count: 0
  slug: incident-manager-delete-resource-policy-output-structure
- name: Incident Manager Delete Response Plan Input Structure
  property_count: 1
  slug: incident-manager-delete-response-plan-input-structure
- name: Incident Manager Delete Response Plan Output Structure
  property_count: 0
  slug: incident-manager-delete-response-plan-output-structure
- name: Incident Manager Delete Timeline Event Input Structure
  property_count: 2
  slug: incident-manager-delete-timeline-event-input-structure
- name: Incident Manager Delete Timeline Event Output Structure
  property_count: 0
  slug: incident-manager-delete-timeline-event-output-structure
- name: Incident Manager Dynamic Ssm Parameter Value Structure
  property_count: 1
  slug: incident-manager-dynamic-ssm-parameter-value-structure
- name: Incident Manager Dynamic Ssm Parameters Structure
  property_count: 0
  slug: incident-manager-dynamic-ssm-parameters-structure
- name: Incident Manager Empty Chat Channel Structure
  property_count: 0
  slug: incident-manager-empty-chat-channel-structure
- name: Incident Manager Engagement Set Structure
  property_count: 0
  slug: incident-manager-engagement-set-structure
- name: Incident Manager Event Reference List Structure
  property_count: 0
  slug: incident-manager-event-reference-list-structure
- name: Incident Manager Event Reference Structure
  property_count: 2
  slug: incident-manager-event-reference-structure
- name: Incident Manager Event Summary List Structure
  property_count: 0
  slug: incident-manager-event-summary-list-structure
- name: Incident Manager Event Summary Structure
  property_count: 6
  slug: incident-manager-event-summary-structure
- name: Incident Manager Filter List Structure
  property_count: 0
  slug: incident-manager-filter-list-structure
- name: Incident Manager Filter Structure
  property_count: 2
  slug: incident-manager-filter-structure
- name: Incident Manager Get Incident Record Input Structure
  property_count: 0
  slug: incident-manager-get-incident-record-input-structure
- name: Incident Manager Get Incident Record Output Structure
  property_count: 1
  slug: incident-manager-get-incident-record-output-structure
- name: Incident Manager Get Replication Set Input Structure
  property_count: 0
  slug: incident-manager-get-replication-set-input-structure
- name: Incident Manager Get Replication Set Output Structure
  property_count: 1
  slug: incident-manager-get-replication-set-output-structure
- name: Incident Manager Get Resource Policies Input Structure
  property_count: 2
  slug: incident-manager-get-resource-policies-input-structure
- name: Incident Manager Get Resource Policies Output Structure
  property_count: 2
  slug: incident-manager-get-resource-policies-output-structure
- name: Incident Manager Get Response Plan Input Structure
  property_count: 0
  slug: incident-manager-get-response-plan-input-structure
- name: Incident Manager Get Response Plan Output Structure
  property_count: 8
  slug: incident-manager-get-response-plan-output-structure
- name: Incident Manager Get Timeline Event Input Structure
  property_count: 0
  slug: incident-manager-get-timeline-event-input-structure
- name: Incident Manager Get Timeline Event Output Structure
  property_count: 1
  slug: incident-manager-get-timeline-event-output-structure
- name: Incident Manager Incident Record Source Structure
  property_count: 4
  slug: incident-manager-incident-record-source-structure
- name: Incident Manager Incident Record Status Structure
  property_count: 0
  slug: incident-manager-incident-record-status-structure
- name: Incident Manager Incident Record Structure
  property_count: 14
  slug: incident-manager-incident-record-structure
- name: Incident Manager Incident Record Summary List Structure
  property_count: 0
  slug: incident-manager-incident-record-summary-list-structure
- name: Incident Manager Incident Record Summary Structure
  property_count: 7
  slug: incident-manager-incident-record-summary-structure
- name: Incident Manager Incident Template Structure
  property_count: 6
  slug: incident-manager-incident-template-structure
- name: Incident Manager Integer List Structure
  property_count: 0
  slug: incident-manager-integer-list-structure
- name: Incident Manager Integration Structure
  property_count: 1
  slug: incident-manager-integration-structure
- name: Incident Manager Integrations Structure
  property_count: 0
  slug: incident-manager-integrations-structure
- name: Incident Manager Item Identifier Structure
  property_count: 2
  slug: incident-manager-item-identifier-structure
- name: Incident Manager Item Type Structure
  property_count: 0
  slug: incident-manager-item-type-structure
- name: Incident Manager Item Value Structure
  property_count: 4
  slug: incident-manager-item-value-structure
- name: Incident Manager List Incident Records Input Structure
  property_count: 3
  slug: incident-manager-list-incident-records-input-structure
- name: Incident Manager List Incident Records Output Structure
  property_count: 2
  slug: incident-manager-list-incident-records-output-structure
- name: Incident Manager List Related Items Input Structure
  property_count: 3
  slug: incident-manager-list-related-items-input-structure
- name: Incident Manager List Related Items Output Structure
  property_count: 2
  slug: incident-manager-list-related-items-output-structure
- name: Incident Manager List Replication Sets Input Structure
  property_count: 2
  slug: incident-manager-list-replication-sets-input-structure
- name: Incident Manager List Replication Sets Output Structure
  property_count: 2
  slug: incident-manager-list-replication-sets-output-structure
- name: Incident Manager List Response Plans Input Structure
  property_count: 2
  slug: incident-manager-list-response-plans-input-structure
- name: Incident Manager List Response Plans Output Structure
  property_count: 2
  slug: incident-manager-list-response-plans-output-structure
- name: Incident Manager List Tags For Resource Request Structure
  property_count: 0
  slug: incident-manager-list-tags-for-resource-request-structure
- name: Incident Manager List Tags For Resource Response Structure
  property_count: 1
  slug: incident-manager-list-tags-for-resource-response-structure
- name: Incident Manager List Timeline Events Input Structure
  property_count: 6
  slug: incident-manager-list-timeline-events-input-structure
- name: Incident Manager List Timeline Events Output Structure
  property_count: 2
  slug: incident-manager-list-timeline-events-output-structure
- name: Incident Manager Notification Target Item Structure
  property_count: 1
  slug: incident-manager-notification-target-item-structure
- name: Incident Manager Notification Target Set Structure
  property_count: 0
  slug: incident-manager-notification-target-set-structure
- name: Incident Manager Pager Duty Configuration Structure
  property_count: 3
  slug: incident-manager-pager-duty-configuration-structure
- name: Incident Manager Pager Duty Incident Configuration Structure
  property_count: 1
  slug: incident-manager-pager-duty-incident-configuration-structure
- name: Incident Manager Pager Duty Incident Detail Structure
  property_count: 3
  slug: incident-manager-pager-duty-incident-detail-structure
- name: Incident Manager Put Resource Policy Input Structure
  property_count: 2
  slug: incident-manager-put-resource-policy-input-structure
- name: Incident Manager Put Resource Policy Output Structure
  property_count: 1
  slug: incident-manager-put-resource-policy-output-structure
- name: Incident Manager Region Info Map Structure
  property_count: 0
  slug: incident-manager-region-info-map-structure
- name: Incident Manager Region Info Structure
  property_count: 4
  slug: incident-manager-region-info-structure
- name: Incident Manager Region Map Input Structure
  property_count: 0
  slug: incident-manager-region-map-input-structure
- name: Incident Manager Region Map Input Value Structure
  property_count: 1
  slug: incident-manager-region-map-input-value-structure
- name: Incident Manager Region Status Structure
  property_count: 0
  slug: incident-manager-region-status-structure
- name: Incident Manager Related Item List Structure
  property_count: 0
  slug: incident-manager-related-item-list-structure
- name: Incident Manager Related Item Structure
  property_count: 3
  slug: incident-manager-related-item-structure
- name: Incident Manager Related Items Update Structure
  property_count: 2
  slug: incident-manager-related-items-update-structure
- name: Incident Manager Replication Set Arn List Structure
  property_count: 0
  slug: incident-manager-replication-set-arn-list-structure
- name: Incident Manager Replication Set Status Structure
  property_count: 0
  slug: incident-manager-replication-set-status-structure
- name: Incident Manager Replication Set Structure
  property_count: 8
  slug: incident-manager-replication-set-structure
- name: Incident Manager Resource Policy List Structure
  property_count: 0
  slug: incident-manager-resource-policy-list-structure
- name: Incident Manager Resource Policy Structure
  property_count: 3
  slug: incident-manager-resource-policy-structure
- name: Incident Manager Response Plan Summary List Structure
  property_count: 0
  slug: incident-manager-response-plan-summary-list-structure
- name: Incident Manager Response Plan Summary Structure
  property_count: 3
  slug: incident-manager-response-plan-summary-structure
- name: Incident Manager Sort Order Structure
  property_count: 0
  slug: incident-manager-sort-order-structure
- name: Incident Manager Ssm Automation Structure
  property_count: 6
  slug: incident-manager-ssm-automation-structure
- name: Incident Manager Ssm Parameter Values Structure
  property_count: 0
  slug: incident-manager-ssm-parameter-values-structure
- name: Incident Manager Ssm Parameters Structure
  property_count: 0
  slug: incident-manager-ssm-parameters-structure
- name: Incident Manager Ssm Target Account Structure
  property_count: 0
  slug: incident-manager-ssm-target-account-structure
- name: Incident Manager Start Incident Input Structure
  property_count: 6
  slug: incident-manager-start-incident-input-structure
- name: Incident Manager Start Incident Output Structure
  property_count: 1
  slug: incident-manager-start-incident-output-structure
- name: Incident Manager String List Structure
  property_count: 0
  slug: incident-manager-string-list-structure
- name: Incident Manager Tag Key List Structure
  property_count: 0
  slug: incident-manager-tag-key-list-structure
- name: Incident Manager Tag Map Structure
  property_count: 0
  slug: incident-manager-tag-map-structure
- name: Incident Manager Tag Map Update Structure
  property_count: 0
  slug: incident-manager-tag-map-update-structure
- name: Incident Manager Tag Resource Request Structure
  property_count: 1
  slug: incident-manager-tag-resource-request-structure
- name: Incident Manager Tag Resource Response Structure
  property_count: 0
  slug: incident-manager-tag-resource-response-structure
- name: Incident Manager Timeline Event Sort Structure
  property_count: 0
  slug: incident-manager-timeline-event-sort-structure
- name: Incident Manager Timeline Event Structure
  property_count: 7
  slug: incident-manager-timeline-event-structure
- name: Incident Manager Trigger Details Structure
  property_count: 4
  slug: incident-manager-trigger-details-structure
- name: Incident Manager Untag Resource Request Structure
  property_count: 0
  slug: incident-manager-untag-resource-request-structure
- name: Incident Manager Untag Resource Response Structure
  property_count: 0
  slug: incident-manager-untag-resource-response-structure
- name: Incident Manager Update Deletion Protection Input Structure
  property_count: 3
  slug: incident-manager-update-deletion-protection-input-structure
- name: Incident Manager Update Deletion Protection Output Structure
  property_count: 0
  slug: incident-manager-update-deletion-protection-output-structure
- name: Incident Manager Update Incident Record Input Structure
  property_count: 8
  slug: incident-manager-update-incident-record-input-structure
- name: Incident Manager Update Incident Record Output Structure
  property_count: 0
  slug: incident-manager-update-incident-record-output-structure
- name: Incident Manager Update Related Items Input Structure
  property_count: 3
  slug: incident-manager-update-related-items-input-structure
- name: Incident Manager Update Related Items Output Structure
  property_count: 0
  slug: incident-manager-update-related-items-output-structure
- name: Incident Manager Update Replication Set Action Structure
  property_count: 2
  slug: incident-manager-update-replication-set-action-structure
- name: Incident Manager Update Replication Set Input Actions List Structure
  property_count: 0
  slug: incident-manager-update-replication-set-input-actions-list-structure
- name: Incident Manager Update Replication Set Input Structure
  property_count: 3
  slug: incident-manager-update-replication-set-input-structure
- name: Incident Manager Update Replication Set Output Structure
  property_count: 0
  slug: incident-manager-update-replication-set-output-structure
- name: Incident Manager Update Response Plan Input Structure
  property_count: 13
  slug: incident-manager-update-response-plan-input-structure
- name: Incident Manager Update Response Plan Output Structure
  property_count: 0
  slug: incident-manager-update-response-plan-output-structure
- name: Incident Manager Update Timeline Event Input Structure
  property_count: 7
  slug: incident-manager-update-timeline-event-input-structure
- name: Incident Manager Update Timeline Event Output Structure
  property_count: 0
  slug: incident-manager-update-timeline-event-output-structure
- name: Incident Manager Variable Type Structure
  property_count: 0
  slug: incident-manager-variable-type-structure
jsonld:
- class_count: 100
  name: Amazon Incident Manager Context
  property_count: 108
  slug: amazon-incident-manager-context
layout: provider
modified: '2026-05-19'
name: Amazon Incident Manager
nav: Providers
network: true
overview: 'Amazon Incident Manager is listed with 34 APIs on the [APIs.io](https://apis.io/) network, including DeleteResourcePolicy API, PutResourcePolicy API, Tags API, and 31 more. Tagged areas include Automation, Amazon Web Services, DevOps, and Incident Management.


  The Amazon Incident Manager catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Incident Manager''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, developer console, and 45 more developer resources.'
plans:
- name: Amazon Incident Manager Plans Pricing
  plan_count: 8
  slug: amazon-incident-manager-plans-pricing
- name: Amazon Incident Manager Price Estimates
  plan_count: 0
  slug: amazon-incident-manager-price-estimates
random_paper: 33
rate_limits:
- limit_count: 5
  name: Amazon Incident Manager Rate Limits
  slug: amazon-incident-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Incident Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-incident-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Amazon Incident Manager API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: amazon-incident-manager-rules
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Amazon Incident Manager API Rules
  rule_count: 19
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 9
  slug: amazon-incident-manager-spectral-rules
score:
  band: exemplar
  composite: 74.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.25
  coverage:
    artifact_dirs: 45
    catalog_earned: 82.0
    catalog_earned_first_party: 12.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 81.4
    developer_ergonomics: 70.9
    discoverability: 82.1
    operational_transparency: 42.9
  previous_composite: 74.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 34
    mcp: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-incident-manager/amazon-incident-manager-2026-06-20T171704.png
security:
- kind: authentication
  name: Amazon Incident Manager Authentication
  slug: amazon-incident-manager-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Incident Manager Domain Security
  slug: amazon-incident-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Incident Manager Vulnerability Disclosure
  slug: amazon-incident-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Incident Manager Trust Center
  slug: amazon-incident-manager-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-incident-manager
tags:
- Automation
- Amazon Web Services
- DevOps
- Incident Management
use_cases:
- description: Define escalation policies and on-call schedules to ensure the right responders are engaged.
  name: On-Call Management
- description: Integrate with CloudWatch alarms and EventBridge to automatically trigger response plans.
  name: Automated Incident Detection
- description: Coordinate incident response across multiple teams with shared incident channels.
  name: Cross-Team Coordination
- description: Maintain incident timelines and analysis reports for regulatory compliance and audits.
  name: Compliance and Audit
website: https://aws.amazon.com/systems-manager/
---
