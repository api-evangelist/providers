---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Amazon X-Ray Agentic Access
  operation_count: 39
  slug: amazon-xray-agentic-access
  summary_line: 39 operations · 18 acting
api_count: 32
apis:
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The CreateGroup API from Amazon X-Ray — 1 operation(s) for creategroup.
  name: Amazon X-Ray CreateGroup API
  phrasing_intents:
  - id: CreateGroup
    intent: Create a group for filtering traces
    question: How do I create a group to filter traces by service or error rate?
  phrasing_ops: 1
  slug: amazon-xray-creategroup-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The CreateSamplingRule API from Amazon X-Ray — 1 operation(s) for createsamplingrule.
  name: Amazon X-Ray CreateSamplingRule API
  phrasing_intents:
  - id: CreateSamplingRule
    intent: Create a sampling rule
    question: How do I control how often X-Ray traces are recorded for my app?
  phrasing_ops: 1
  slug: amazon-xray-createsamplingrule-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The DeleteResourcePolicy API from Amazon X-Ray — 1 operation(s) for deleteresourcepolicy.
  name: Amazon X-Ray DeleteResourcePolicy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a resource policy
    question: How do I remove a resource policy from my account?
  phrasing_ops: 1
  slug: amazon-xray-deleteresourcepolicy-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The DeleteSamplingRule API from Amazon X-Ray — 1 operation(s) for deletesamplingrule.
  name: Amazon X-Ray DeleteSamplingRule API
  phrasing_intents:
  - id: DeleteSamplingRule
    intent: Delete a sampling rule
    question: How do I remove a custom sampling rule from X-Ray?
  phrasing_ops: 1
  slug: amazon-xray-deletesamplingrule-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The EncryptionConfig API from Amazon X-Ray — 1 operation(s) for encryptionconfig.
  name: Amazon X-Ray EncryptionConfig API
  phrasing_intents:
  - id: GetEncryptionConfig
    intent: Get the X-Ray encryption configuration
    question: Which KMS key is X-Ray using to encrypt its data?
  phrasing_ops: 1
  slug: amazon-xray-encryptionconfig-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The GetSamplingRules API from Amazon X-Ray — 1 operation(s) for getsamplingrules.
  name: Amazon X-Ray GetSamplingRules API
  phrasing_intents:
  - id: GetSamplingRules
    intent: Get all sampling rules
    question: What sampling rules are configured for my services?
  phrasing_ops: 1
  slug: amazon-xray-getsamplingrules-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The Groups API from Amazon X-Ray — 1 operation(s) for groups.
  name: Amazon X-Ray Groups API
  phrasing_intents:
  - id: GetGroups
    intent: List active X-Ray groups
    question: Which groups are active in my X-Ray account?
  phrasing_ops: 1
  slug: amazon-xray-groups-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The Insight API from Amazon X-Ray — 1 operation(s) for insight.
  name: Amazon X-Ray Insight API
  phrasing_intents:
  - id: GetInsight
    intent: Get a service insight summary
    question: Which services are most impacted by a detected anomaly?
  phrasing_ops: 1
  slug: amazon-xray-insight-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The InsightEvents API from Amazon X-Ray — 1 operation(s) for insightevents.
  name: Amazon X-Ray InsightEvents API
  phrasing_intents:
  - id: GetInsightEvents
    intent: List events of an X-Ray insight
    question: What happened in the impact timeline of an X-Ray insight?
  phrasing_ops: 1
  slug: amazon-xray-insightevents-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The InsightImpactGraph API from Amazon X-Ray — 1 operation(s) for insightimpactgraph.
  name: Amazon X-Ray InsightImpactGraph API
  phrasing_intents:
  - id: GetInsightImpactGraph
    intent: Get the impact graph for an insight
    question: How do I see which services were affected by a specific trace insight?
  phrasing_ops: 1
  slug: amazon-xray-insightimpactgraph-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The InsightSummaries API from Amazon X-Ray — 1 operation(s) for insightsummaries.
  name: Amazon X-Ray InsightSummaries API
  phrasing_intents:
  - id: GetInsightSummaries
    intent: Summarize service insights over a time range
    question: How do I get insight summaries for a service group?
  phrasing_ops: 1
  slug: amazon-xray-insightsummaries-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The ListResourcePolicies API from Amazon X-Ray — 1 operation(s) for listresourcepolicies.
  name: Amazon X-Ray ListResourcePolicies API
  phrasing_intents:
  - id: ListResourcePolicies
    intent: List resource policies in an account
    question: Which resource policies are configured in my AWS account?
  phrasing_ops: 1
  slug: amazon-xray-listresourcepolicies-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The PutEncryptionConfig API from Amazon X-Ray — 1 operation(s) for putencryptionconfig.
  name: Amazon X-Ray PutEncryptionConfig API
  phrasing_intents:
  - id: PutEncryptionConfig
    intent: Update X-Ray encryption settings
    question: How do I encrypt X-Ray trace data with my own KMS key?
  phrasing_ops: 1
  slug: amazon-xray-putencryptionconfig-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The PutResourcePolicy API from Amazon X-Ray — 1 operation(s) for putresourcepolicy.
  name: Amazon X-Ray PutResourcePolicy API
  phrasing_intents:
  - id: PutResourcePolicy
    intent: Grant services access to X-Ray
    question: How do I let another AWS account read my X-Ray traces?
  phrasing_ops: 1
  slug: amazon-xray-putresourcepolicy-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The Sampling API from Amazon X-Ray — 1 operation(s) for sampling.
  name: Amazon X-Ray Sampling API
  phrasing_intents:
  - id: GetSamplingRules
    intent: Get sampling rules
    question: What sampling rules are configured for my services?
  phrasing_ops: 1
  slug: amazon-xray-sampling-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The SamplingStatisticSummaries API from Amazon X-Ray — 1 operation(s) for samplingstatisticsummaries.
  name: Amazon X-Ray SamplingStatisticSummaries API
  phrasing_intents:
  - id: GetSamplingStatisticSummaries
    intent: Get recent sampling rule results
    question: How has sampling been performing across all rules recently?
  phrasing_ops: 1
  slug: amazon-xray-samplingstatisticsummaries-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The SamplingTargets API from Amazon X-Ray — 1 operation(s) for samplingtargets.
  name: Amazon X-Ray SamplingTargets API
  phrasing_intents:
  - id: GetSamplingTargets
    intent: Request sampling quotas for rules
    question: How do I get sampling quotas for the rules my service uses?
  phrasing_ops: 1
  slug: amazon-xray-samplingtargets-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The Service Graph API from Amazon X-Ray — 1 operation(s) for service graph.
  name: Amazon X-Ray Service Graph API
  phrasing_intents:
  - id: GetServiceGraph
    intent: Get a service graph for a time window
    question: How do I see the service graph for a specific time range?
  phrasing_ops: 1
  slug: amazon-xray-service-graph-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The TelemetryRecords API from Amazon X-Ray — 1 operation(s) for telemetryrecords.
  name: Amazon X-Ray TelemetryRecords API
  phrasing_intents:
  - id: PutTelemetryRecords
    intent: Upload telemetry records
    question: How does the X-Ray daemon send telemetry data?
  phrasing_ops: 1
  slug: amazon-xray-telemetryrecords-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The TimeSeriesServiceStatistics API from Amazon X-Ray — 1 operation(s) for timeseriesservicestatistics.
  name: Amazon X-Ray TimeSeriesServiceStatistics API
  phrasing_intents:
  - id: GetTimeSeriesServiceStatistics
    intent: Get time series service statistics
    question: How do I get service statistics as a time series over a time range?
  phrasing_ops: 1
  slug: amazon-xray-timeseriesservicestatistics-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The TraceGraph API from Amazon X-Ray — 1 operation(s) for tracegraph.
  name: Amazon X-Ray TraceGraph API
  phrasing_intents:
  - id: GetTraceGraph
    intent: Get a service graph for trace IDs
    question: Can I get a service graph for specific trace IDs?
  phrasing_ops: 1
  slug: amazon-xray-tracegraph-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The Traces API from Amazon X-Ray — 2 operation(s) for traces.
  name: Amazon X-Ray Traces API
  phrasing_intents:
  - id: BatchGetTraces
    intent: Get full trace documents by ID
    question: Can I fetch the full segment documents for specific trace IDs?
  - id: GetTraceSummaries
    intent: List trace summaries for a time range
    question: How do I get trace IDs for a time window before fetching the full traces?
  phrasing_ops: 2
  slug: amazon-xray-traces-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The TraceSegments API from Amazon X-Ray — 1 operation(s) for tracesegments.
  name: Amazon X-Ray TraceSegments API
  phrasing_intents:
  - id: PutTraceSegments
    intent: Upload trace segments to X-Ray
    question: How do I send completed or in-progress segments to X-Ray for a trace?
  phrasing_ops: 1
  slug: amazon-xray-tracesegments-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The TraceSummaries API from Amazon X-Ray — 1 operation(s) for tracesummaries.
  name: Amazon X-Ray TraceSummaries API
  phrasing_intents:
  - id: GetTraceSummaries
    intent: Summarize traces over a time range
    question: Can I get trace summaries for a time window instead of full traces?
  phrasing_ops: 1
  slug: amazon-xray-tracesummaries-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The UpdateSamplingRule API from Amazon X-Ray — 1 operation(s) for updatesamplingrule.
  name: Amazon X-Ray UpdateSamplingRule API
  phrasing_intents:
  - id: UpdateSamplingRule
    intent: Update a sampling rule
    question: How do I change the configuration of an existing sampling rule?
  phrasing_ops: 1
  slug: amazon-xray-updatesamplingrule-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The Xray Operations API from Amazon X-Ray — 8 operation(s) for xray operations.
  name: Amazon X-Ray Xray Operations API
  phrasing_intents:
  - id: CancelTraceRetrieval
    intent: Cancel a trace retrieval job
    question: How do I stop a trace retrieval that's still running?
  - id: GetIndexingRules
    intent: List indexing rules for trace sampling
    question: Which indexing rules are set up for CloudWatch Logs trace sampling?
  - id: GetRetrievedTracesGraph
    intent: Get the service graph of retrieved traces
    question: How do I see the service graph for traces I already retrieved?
  - id: GetTraceSegmentDestination
    intent: Get where trace segments are sent
    question: Which destination is receiving trace segments sent to PutTraceSegments?
  - id: ListRetrievedTraces
    intent: List traces retrieved by a retrieval token
    question: Can I pull the traces back from a trace retrieval I started, and in which format?
  - id: StartTraceRetrieval
    intent: Start retrieving traces from a log group
    question: How do I retrieve traces from the CloudWatch log group generated by Transaction Search?
  - id: UpdateIndexingRule
    intent: Update an indexing rule
    question: How do I change the sampling rule for spans from CloudWatch Logs?
  - id: UpdateTraceSegmentDestination
    intent: Change where trace segments are sent
    question: How do I send trace segments to CloudWatch Logs for Transaction Search?
  phrasing_ops: 8
  slug: amazon-xray-operations-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The Delete Group API from Amazon X-Ray — 1 operation(s) for delete group.
  name: Amazon X-Ray Delete Group API
  phrasing_intents:
  - id: DeleteGroup
    intent: Delete a group resource
    question: How do I delete a group I created in X-Ray?
  phrasing_ops: 1
  slug: amazon-xray-delete-group-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The Get Group API from Amazon X-Ray — 1 operation(s) for get group.
  name: Amazon X-Ray Get Group API
  phrasing_intents:
  - id: GetGroup
    intent: Get a group's details
    question: How do I look up the details of a group in X-Ray?
  phrasing_ops: 1
  slug: amazon-xray-get-group-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The List Tags For Resource API from Amazon X-Ray — 1 operation(s) for list tags for resource.
  name: Amazon X-Ray List Tags For Resource API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an X-Ray group or sampling rule
    question: Which tags are applied to an X-Ray group?
  phrasing_ops: 1
  slug: amazon-xray-list-tags-for-resource-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The Tag Resource API from Amazon X-Ray — 1 operation(s) for tag resource.
  name: Amazon X-Ray Tag Resource API
  phrasing_intents:
  - id: TagResource
    intent: Tag an X-Ray group or sampling rule
    question: How do I tag an existing X-Ray group or sampling rule?
  phrasing_ops: 1
  slug: amazon-xray-tag-resource-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The Untag Resource API from Amazon X-Ray — 1 operation(s) for untag resource.
  name: Amazon X-Ray Untag Resource API
  phrasing_intents:
  - id: UntagResource
    intent: Remove tags from an X-Ray group or sampling rule
    question: How do I remove tags from an X-Ray group?
  phrasing_ops: 1
  slug: amazon-xray-untag-resource-api
- baseURL: https://xray.amazonaws.com
  baseurl_source: declared
  description: The Update Group API from Amazon X-Ray — 1 operation(s) for update group.
  name: Amazon X-Ray Update Group API
  phrasing_intents:
  - id: UpdateGroup
    intent: Update a trace group
    question: How do I change the filter expression of a trace group?
  phrasing_ops: 1
  slug: amazon-xray-update-group-api
artifact_total: 763
collections:
- collection_type: postman
  name: AWS X-Ray CreateGroup API
  slug: postman-amazon-xray-creategroup-api
- collection_type: postman
  name: AWS X-Ray CreateGroup CreateSamplingRule API
  slug: postman-amazon-xray-createsamplingrule-api
- collection_type: postman
  name: AWS X-Ray CreateGroup DeleteGroup API
  slug: postman-amazon-xray-deletegroup-api
- collection_type: postman
  name: AWS X-Ray CreateGroup DeleteResourcePolicy API
  slug: postman-amazon-xray-deleteresourcepolicy-api
- collection_type: postman
  name: AWS X-Ray CreateGroup DeleteSamplingRule API
  slug: postman-amazon-xray-deletesamplingrule-api
- collection_type: postman
  name: AWS X-Ray CreateGroup EncryptionConfig API
  slug: postman-amazon-xray-encryptionconfig-api
- collection_type: postman
  name: AWS X-Ray CreateGroup GetGroup API
  slug: postman-amazon-xray-getgroup-api
- collection_type: postman
  name: AWS X-Ray CreateGroup GetSamplingRules API
  slug: postman-amazon-xray-getsamplingrules-api
- collection_type: postman
  name: AWS X-Ray CreateGroup Groups API
  slug: postman-amazon-xray-groups-api
- collection_type: postman
  name: AWS X-Ray CreateGroup Insight API
  slug: postman-amazon-xray-insight-api
- collection_type: postman
  name: AWS X-Ray CreateGroup InsightEvents API
  slug: postman-amazon-xray-insightevents-api
- collection_type: postman
  name: AWS X-Ray CreateGroup InsightImpactGraph API
  slug: postman-amazon-xray-insightimpactgraph-api
- collection_type: postman
  name: AWS X-Ray CreateGroup InsightSummaries API
  slug: postman-amazon-xray-insightsummaries-api
- collection_type: postman
  name: AWS X-Ray CreateGroup ListResourcePolicies API
  slug: postman-amazon-xray-listresourcepolicies-api
- collection_type: postman
  name: AWS X-Ray CreateGroup ListTagsForResource API
  slug: postman-amazon-xray-listtagsforresource-api
- collection_type: postman
  name: AWS X-Ray CreateGroup PutEncryptionConfig API
  slug: postman-amazon-xray-putencryptionconfig-api
- collection_type: postman
  name: AWS X-Ray CreateGroup PutResourcePolicy API
  slug: postman-amazon-xray-putresourcepolicy-api
- collection_type: postman
  name: AWS X-Ray CreateGroup Sampling API
  slug: postman-amazon-xray-sampling-api
- collection_type: postman
  name: AWS X-Ray CreateGroup SamplingStatisticSummaries API
  slug: postman-amazon-xray-samplingstatisticsummaries-api
- collection_type: postman
  name: AWS X-Ray CreateGroup SamplingTargets API
  slug: postman-amazon-xray-samplingtargets-api
- collection_type: postman
  name: AWS X-Ray CreateGroup Service Graph API
  slug: postman-amazon-xray-service-graph-api
- collection_type: postman
  name: AWS X-Ray CreateGroup ServiceGraph API
  slug: postman-amazon-xray-servicegraph-api
- collection_type: postman
  name: AWS X-Ray CreateGroup TagResource API
  slug: postman-amazon-xray-tagresource-api
- collection_type: postman
  name: AWS X-Ray CreateGroup TelemetryRecords API
  slug: postman-amazon-xray-telemetryrecords-api
- collection_type: postman
  name: AWS X-Ray CreateGroup TimeSeriesServiceStatistics API
  slug: postman-amazon-xray-timeseriesservicestatistics-api
- collection_type: postman
  name: AWS X-Ray CreateGroup TraceGraph API
  slug: postman-amazon-xray-tracegraph-api
- collection_type: postman
  name: AWS X-Ray CreateGroup Traces API
  slug: postman-amazon-xray-traces-api
- collection_type: postman
  name: AWS X-Ray CreateGroup TraceSegments API
  slug: postman-amazon-xray-tracesegments-api
- collection_type: postman
  name: AWS X-Ray CreateGroup TraceSummaries API
  slug: postman-amazon-xray-tracesummaries-api
- collection_type: postman
  name: AWS X-Ray CreateGroup UntagResource API
  slug: postman-amazon-xray-untagresource-api
- collection_type: postman
  name: AWS X-Ray CreateGroup UpdateGroup API
  slug: postman-amazon-xray-updategroup-api
- collection_type: postman
  name: AWS X-Ray CreateGroup UpdateSamplingRule API
  slug: postman-amazon-xray-updatesamplingrule-api
- collection_type: open
  name: AWS X-Ray CreateGroup API
  slug: open-amazon-xray-creategroup-api
- collection_type: open
  name: AWS X-Ray CreateGroup CreateSamplingRule API
  slug: open-amazon-xray-createsamplingrule-api
- collection_type: open
  name: AWS X-Ray CreateGroup DeleteGroup API
  slug: open-amazon-xray-deletegroup-api
- collection_type: open
  name: AWS X-Ray CreateGroup DeleteResourcePolicy API
  slug: open-amazon-xray-deleteresourcepolicy-api
- collection_type: open
  name: AWS X-Ray CreateGroup DeleteSamplingRule API
  slug: open-amazon-xray-deletesamplingrule-api
- collection_type: open
  name: AWS X-Ray CreateGroup EncryptionConfig API
  slug: open-amazon-xray-encryptionconfig-api
- collection_type: open
  name: AWS X-Ray CreateGroup GetGroup API
  slug: open-amazon-xray-getgroup-api
- collection_type: open
  name: AWS X-Ray CreateGroup GetSamplingRules API
  slug: open-amazon-xray-getsamplingrules-api
- collection_type: open
  name: AWS X-Ray CreateGroup Groups API
  slug: open-amazon-xray-groups-api
- collection_type: open
  name: AWS X-Ray CreateGroup Insight API
  slug: open-amazon-xray-insight-api
- collection_type: open
  name: AWS X-Ray CreateGroup InsightEvents API
  slug: open-amazon-xray-insightevents-api
- collection_type: open
  name: AWS X-Ray CreateGroup InsightImpactGraph API
  slug: open-amazon-xray-insightimpactgraph-api
- collection_type: open
  name: AWS X-Ray CreateGroup InsightSummaries API
  slug: open-amazon-xray-insightsummaries-api
- collection_type: open
  name: AWS X-Ray CreateGroup ListResourcePolicies API
  slug: open-amazon-xray-listresourcepolicies-api
- collection_type: open
  name: AWS X-Ray CreateGroup ListTagsForResource API
  slug: open-amazon-xray-listtagsforresource-api
- collection_type: open
  name: AWS X-Ray CreateGroup PutEncryptionConfig API
  slug: open-amazon-xray-putencryptionconfig-api
- collection_type: open
  name: AWS X-Ray CreateGroup PutResourcePolicy API
  slug: open-amazon-xray-putresourcepolicy-api
- collection_type: open
  name: AWS X-Ray CreateGroup Sampling API
  slug: open-amazon-xray-sampling-api
- collection_type: open
  name: AWS X-Ray CreateGroup SamplingStatisticSummaries API
  slug: open-amazon-xray-samplingstatisticsummaries-api
- collection_type: open
  name: AWS X-Ray CreateGroup SamplingTargets API
  slug: open-amazon-xray-samplingtargets-api
- collection_type: open
  name: AWS X-Ray CreateGroup Service Graph API
  slug: open-amazon-xray-service-graph-api
- collection_type: open
  name: AWS X-Ray CreateGroup ServiceGraph API
  slug: open-amazon-xray-servicegraph-api
- collection_type: open
  name: AWS X-Ray CreateGroup TagResource API
  slug: open-amazon-xray-tagresource-api
- collection_type: open
  name: AWS X-Ray CreateGroup TelemetryRecords API
  slug: open-amazon-xray-telemetryrecords-api
- collection_type: open
  name: AWS X-Ray CreateGroup TimeSeriesServiceStatistics API
  slug: open-amazon-xray-timeseriesservicestatistics-api
- collection_type: open
  name: AWS X-Ray CreateGroup TraceGraph API
  slug: open-amazon-xray-tracegraph-api
- collection_type: open
  name: AWS X-Ray CreateGroup Traces API
  slug: open-amazon-xray-traces-api
- collection_type: open
  name: AWS X-Ray CreateGroup TraceSegments API
  slug: open-amazon-xray-tracesegments-api
- collection_type: open
  name: AWS X-Ray CreateGroup TraceSummaries API
  slug: open-amazon-xray-tracesummaries-api
- collection_type: open
  name: AWS X-Ray CreateGroup UntagResource API
  slug: open-amazon-xray-untagresource-api
- collection_type: open
  name: AWS X-Ray CreateGroup UpdateGroup API
  slug: open-amazon-xray-updategroup-api
- collection_type: open
  name: AWS X-Ray CreateGroup UpdateSamplingRule API
  slug: open-amazon-xray-updatesamplingrule-api
- collection_type: open
  name: Amazon X-Ray API
  slug: open-amazon-xray
common:
- group: design
  href: https://artifacts.apis.io/amazon-xray/rules/amazon-xray-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-xray-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-xray/rules/amazon-xray-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-xray-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-xray/rules/amazon-xray-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-xray-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-xray/vocabulary/amazon-xray-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-xray-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-xray/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-xray/data-model/amazon-xray-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-xray-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-xray/changelog/amazon-xray-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-xray-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-xray/conventions/amazon-xray-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-xray-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/xray/latest/devguide/xray-sdk-migration.html
- group: design
  href: https://artifacts.apis.io/amazon-xray/lifecycle/amazon-xray-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-xray-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-xray/errors/amazon-xray-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-xray-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-xray/errors/amazon-xray-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-xray-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-xray/conformance/amazon-xray-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-xray-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-xray/llms/amazon-xray-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-xray-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-xray/well-known/amazon-xray-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-xray-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-xray/well-known/amazon-xray-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-xray-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-xray/well-known/amazon-xray-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-xray-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-xray/hosts/amazon-xray-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-xray-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-xray/vendors/amazon-xray-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-xray-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-xray/packages/amazon-xray-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-xray-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/cloudwatch/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-xray/plans/amazon-xray-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-xray-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-xray/rate-limits/amazon-xray-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-xray-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-xray/finops/amazon-xray-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-xray-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-xray/capabilities/amazon-xray-capability-edges.yml
  title: Amazon X-Ray Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-xray-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-x-ray/overview
- group: agent
  href: https://artifacts.apis.io/amazon-xray/agentic-access/amazon-xray-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-xray-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-xray/security/amazon-xray-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-xray-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-xray/security/amazon-xray-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-xray-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-xray/security/amazon-xray-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-xray-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-xray/authentication/amazon-xray-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-xray-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/xray/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/xray/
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
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/developer/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/xray/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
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
  url: https://stackoverflow.com/questions/tagged/aws-xray
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-xray/rules/amazon-xray-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-xray-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-xray/vocabulary/amazon-xray-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-xray-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-xray/terms/amazon-xray-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-xray-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-xray/privacy/amazon-xray-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-xray-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-xray/compliance/amazon-xray-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-xray-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-xray/eligibility/amazon-xray-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-xray-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-xray/ai-preferences/amazon-xray-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-xray-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-xray/data-license/amazon-xray-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-xray-data-license.yml
created: '2024-01-15'
description: AWS X-Ray is a distributed tracing service that helps developers analyze and debug production applications, providing end-to-end visibility into requests as they travel through the application. X-Ray provides service maps, trace analysis, sampling rules, group filtering, and AI-powered insights for identifying performance bottlenecks and errors across microservices and serverless architectures.
examples:
- key_count: 3
  name: Xray Alias Example
  slug: xray-alias-example
- key_count: 3
  name: Xray Annotation Value Example
  slug: xray-annotation-value-example
- key_count: 1
  name: Xray Anomalous Service Example
  slug: xray-anomalous-service-example
- key_count: 1
  name: Xray Availability Zone Detail Example
  slug: xray-availability-zone-detail-example
- key_count: 6
  name: Xray Backend Connection Errors Example
  slug: xray-backend-connection-errors-example
- key_count: 2
  name: Xray Batch Get Traces Request Example
  slug: xray-batch-get-traces-request-example
- key_count: 3
  name: Xray Batch Get Traces Result Example
  slug: xray-batch-get-traces-result-example
- key_count: 4
  name: Xray Create Group Request Example
  slug: xray-create-group-request-example
- key_count: 1
  name: Xray Create Group Result Example
  slug: xray-create-group-result-example
- key_count: 2
  name: Xray Create Sampling Rule Request Example
  slug: xray-create-sampling-rule-request-example
- key_count: 1
  name: Xray Create Sampling Rule Result Example
  slug: xray-create-sampling-rule-result-example
- key_count: 2
  name: Xray Delete Group Request Example
  slug: xray-delete-group-request-example
- key_count: 2
  name: Xray Delete Resource Policy Request Example
  slug: xray-delete-resource-policy-request-example
- key_count: 2
  name: Xray Delete Sampling Rule Request Example
  slug: xray-delete-sampling-rule-request-example
- key_count: 1
  name: Xray Delete Sampling Rule Result Example
  slug: xray-delete-sampling-rule-result-example
- key_count: 8
  name: Xray Edge Example
  slug: xray-edge-example
- key_count: 5
  name: Xray Edge Statistics Example
  slug: xray-edge-statistics-example
- key_count: 3
  name: Xray Encryption Config Example
  slug: xray-encryption-config-example
- key_count: 3
  name: Xray Error Root Cause Entity Example
  slug: xray-error-root-cause-entity-example
- key_count: 2
  name: Xray Error Root Cause Example
  slug: xray-error-root-cause-example
- key_count: 6
  name: Xray Error Root Cause Service Example
  slug: xray-error-root-cause-service-example
- key_count: 3
  name: Xray Error Statistics Example
  slug: xray-error-statistics-example
- key_count: 3
  name: Xray Fault Root Cause Entity Example
  slug: xray-fault-root-cause-entity-example
- key_count: 2
  name: Xray Fault Root Cause Example
  slug: xray-fault-root-cause-example
- key_count: 6
  name: Xray Fault Root Cause Service Example
  slug: xray-fault-root-cause-service-example
- key_count: 2
  name: Xray Fault Statistics Example
  slug: xray-fault-statistics-example
- key_count: 2
  name: Xray Forecast Statistics Example
  slug: xray-forecast-statistics-example
- key_count: 1
  name: Xray Get Encryption Config Result Example
  slug: xray-get-encryption-config-result-example
- key_count: 2
  name: Xray Get Group Request Example
  slug: xray-get-group-request-example
- key_count: 1
  name: Xray Get Group Result Example
  slug: xray-get-group-result-example
- key_count: 1
  name: Xray Get Groups Request Example
  slug: xray-get-groups-request-example
- key_count: 2
  name: Xray Get Groups Result Example
  slug: xray-get-groups-result-example
- key_count: 3
  name: Xray Get Insight Events Request Example
  slug: xray-get-insight-events-request-example
- key_count: 2
  name: Xray Get Insight Events Result Example
  slug: xray-get-insight-events-result-example
- key_count: 4
  name: Xray Get Insight Impact Graph Request Example
  slug: xray-get-insight-impact-graph-request-example
- key_count: 7
  name: Xray Get Insight Impact Graph Result Example
  slug: xray-get-insight-impact-graph-result-example
- key_count: 1
  name: Xray Get Insight Request Example
  slug: xray-get-insight-request-example
- key_count: 1
  name: Xray Get Insight Result Example
  slug: xray-get-insight-result-example
- key_count: 7
  name: Xray Get Insight Summaries Request Example
  slug: xray-get-insight-summaries-request-example
- key_count: 2
  name: Xray Get Insight Summaries Result Example
  slug: xray-get-insight-summaries-result-example
- key_count: 1
  name: Xray Get Sampling Rules Request Example
  slug: xray-get-sampling-rules-request-example
- key_count: 2
  name: Xray Get Sampling Rules Result Example
  slug: xray-get-sampling-rules-result-example
- key_count: 1
  name: Xray Get Sampling Statistic Summaries Request Example
  slug: xray-get-sampling-statistic-summaries-request-example
- key_count: 2
  name: Xray Get Sampling Statistic Summaries Result Example
  slug: xray-get-sampling-statistic-summaries-result-example
- key_count: 1
  name: Xray Get Sampling Targets Request Example
  slug: xray-get-sampling-targets-request-example
- key_count: 3
  name: Xray Get Sampling Targets Result Example
  slug: xray-get-sampling-targets-result-example
- key_count: 5
  name: Xray Get Service Graph Request Example
  slug: xray-get-service-graph-request-example
- key_count: 5
  name: Xray Get Service Graph Result Example
  slug: xray-get-service-graph-result-example
- key_count: 8
  name: Xray Get Time Series Service Statistics Request Example
  slug: xray-get-time-series-service-statistics-request-example
- key_count: 3
  name: Xray Get Time Series Service Statistics Result Example
  slug: xray-get-time-series-service-statistics-result-example
- key_count: 2
  name: Xray Get Trace Graph Request Example
  slug: xray-get-trace-graph-request-example
- key_count: 2
  name: Xray Get Trace Graph Result Example
  slug: xray-get-trace-graph-result-example
- key_count: 7
  name: Xray Get Trace Summaries Request Example
  slug: xray-get-trace-summaries-request-example
- key_count: 4
  name: Xray Get Trace Summaries Result Example
  slug: xray-get-trace-summaries-result-example
- key_count: 4
  name: Xray Group Example
  slug: xray-group-example
- key_count: 4
  name: Xray Group Summary Example
  slug: xray-group-summary-example
- key_count: 2
  name: Xray Histogram Entry Example
  slug: xray-histogram-entry-example
- key_count: 5
  name: Xray Http Example
  slug: xray-http-example
- key_count: 5
  name: Xray Insight Event Example
  slug: xray-insight-event-example
- key_count: 12
  name: Xray Insight Example
  slug: xray-insight-example
- key_count: 1
  name: Xray Insight Impact Graph Edge Example
  slug: xray-insight-impact-graph-edge-example
- key_count: 6
  name: Xray Insight Impact Graph Service Example
  slug: xray-insight-impact-graph-service-example
- key_count: 13
  name: Xray Insight Summary Example
  slug: xray-insight-summary-example
- key_count: 2
  name: Xray Insights Configuration Example
  slug: xray-insights-configuration-example
- key_count: 1
  name: Xray Instance Id Detail Example
  slug: xray-instance-id-detail-example
- key_count: 1
  name: Xray List Resource Policies Request Example
  slug: xray-list-resource-policies-request-example
- key_count: 2
  name: Xray List Resource Policies Result Example
  slug: xray-list-resource-policies-result-example
- key_count: 2
  name: Xray List Tags For Resource Request Example
  slug: xray-list-tags-for-resource-request-example
- key_count: 2
  name: Xray List Tags For Resource Response Example
  slug: xray-list-tags-for-resource-response-example
- key_count: 2
  name: Xray Put Encryption Config Request Example
  slug: xray-put-encryption-config-request-example
- key_count: 1
  name: Xray Put Encryption Config Result Example
  slug: xray-put-encryption-config-result-example
- key_count: 4
  name: Xray Put Resource Policy Request Example
  slug: xray-put-resource-policy-request-example
- key_count: 1
  name: Xray Put Resource Policy Result Example
  slug: xray-put-resource-policy-result-example
- key_count: 4
  name: Xray Put Telemetry Records Request Example
  slug: xray-put-telemetry-records-request-example
- key_count: 1
  name: Xray Put Trace Segments Request Example
  slug: xray-put-trace-segments-request-example
- key_count: 1
  name: Xray Put Trace Segments Result Example
  slug: xray-put-trace-segments-result-example
- key_count: 3
  name: Xray Request Impact Statistics Example
  slug: xray-request-impact-statistics-example
- key_count: 1
  name: Xray Resource Arn Detail Example
  slug: xray-resource-arn-detail-example
- key_count: 4
  name: Xray Resource Policy Example
  slug: xray-resource-policy-example
- key_count: 3
  name: Xray Response Time Root Cause Entity Example
  slug: xray-response-time-root-cause-entity-example
- key_count: 2
  name: Xray Response Time Root Cause Example
  slug: xray-response-time-root-cause-example
- key_count: 6
  name: Xray Response Time Root Cause Service Example
  slug: xray-response-time-root-cause-service-example
- key_count: 2
  name: Xray Root Cause Exception Example
  slug: xray-root-cause-exception-example
- key_count: 13
  name: Xray Sampling Rule Example
  slug: xray-sampling-rule-example
- key_count: 3
  name: Xray Sampling Rule Record Example
  slug: xray-sampling-rule-record-example
- key_count: 12
  name: Xray Sampling Rule Update Example
  slug: xray-sampling-rule-update-example
- key_count: 5
  name: Xray Sampling Statistic Summary Example
  slug: xray-sampling-statistic-summary-example
- key_count: 6
  name: Xray Sampling Statistics Document Example
  slug: xray-sampling-statistics-document-example
- key_count: 2
  name: Xray Sampling Strategy Example
  slug: xray-sampling-strategy-example
- key_count: 5
  name: Xray Sampling Target Document Example
  slug: xray-sampling-target-document-example
- key_count: 2
  name: Xray Segment Example
  slug: xray-segment-example
- key_count: 13
  name: Xray Service Example
  slug: xray-service-example
- key_count: 4
  name: Xray Service Id Example
  slug: xray-service-id-example
- key_count: 5
  name: Xray Service Statistics Example
  slug: xray-service-statistics-example
- key_count: 2
  name: Xray Tag Example
  slug: xray-tag-example
- key_count: 2
  name: Xray Tag Resource Request Example
  slug: xray-tag-resource-request-example
- key_count: 6
  name: Xray Telemetry Record Example
  slug: xray-telemetry-record-example
- key_count: 5
  name: Xray Time Series Service Statistics Example
  slug: xray-time-series-service-statistics-example
- key_count: 4
  name: Xray Trace Example
  slug: xray-trace-example
- key_count: 20
  name: Xray Trace Summary Example
  slug: xray-trace-summary-example
- key_count: 2
  name: Xray Trace User Example
  slug: xray-trace-user-example
- key_count: 3
  name: Xray Unprocessed Statistics Example
  slug: xray-unprocessed-statistics-example
- key_count: 3
  name: Xray Unprocessed Trace Segment Example
  slug: xray-unprocessed-trace-segment-example
- key_count: 2
  name: Xray Untag Resource Request Example
  slug: xray-untag-resource-request-example
- key_count: 4
  name: Xray Update Group Request Example
  slug: xray-update-group-request-example
- key_count: 1
  name: Xray Update Group Result Example
  slug: xray-update-group-result-example
- key_count: 1
  name: Xray Update Sampling Rule Request Example
  slug: xray-update-sampling-rule-request-example
- key_count: 1
  name: Xray Update Sampling Rule Result Example
  slug: xray-update-sampling-rule-result-example
- key_count: 2
  name: Xray Value With Service Ids Example
  slug: xray-value-with-service-ids-example
features:
- description: Trace requests as they travel across services, microservices, and serverless functions to identify bottlenecks and errors.
  name: End-to-End Distributed Tracing
- description: Automatically generate visual service maps showing all connected services and their health status and latency.
  name: Service Map Visualization
- description: Create groups with filter expressions to organize and analyze subsets of traces based on service names, URLs, or annotations.
  name: Trace Filtering and Groups
- description: Configurable sampling rules to control the percentage of requests traced, balancing coverage with cost.
  name: Adaptive Sampling
- description: AI-powered automatic detection of anomalies and performance issues with root cause analysis across the service map.
  name: X-Ray Insights
- description: Native tracing support across Lambda, EC2, ECS, EKS, API Gateway, SNS, SQS, and 200+ other AWS services.
  name: AWS Service Integration
- description: X-Ray SDKs for Java, Node.js, Python, Go, Ruby, and .NET for custom application instrumentation.
  name: SDK and Agent Support
- description: Deep integration with Amazon CloudWatch for correlating traces with metrics, logs, and alarms.
  name: CloudWatch Integration
finops:
- has_sources: false
  method: generated
  name: Amazon X-Ray Finops
  primary_unit: request
  service_category: API
  slug: amazon-xray-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-xray.png
integrations:
- description: Automatic tracing of Lambda function invocations and downstream calls.
  name: AWS Lambda
- description: Native tracing of API Gateway requests through backend services.
  name: Amazon API Gateway
- description: Correlation of traces with CloudWatch metrics, logs, and alarms.
  name: Amazon CloudWatch
- description: Service mesh integration for automatic tracing of Envoy-based microservices.
  name: AWS App Mesh
- description: X-Ray supports the OpenTelemetry standard via the AWS Distro for OpenTelemetry.
  name: OpenTelemetry
json_schemas:
- name: BatchGetTracesRequest
  property_count: 2
  slug: amazon-xray-batch-get-traces-request
- name: BatchGetTracesResult
  property_count: 3
  slug: amazon-xray-batch-get-traces-result
- name: CreateGroupRequest
  property_count: 4
  slug: amazon-xray-create-group-request
- name: CreateGroupResult
  property_count: 1
  slug: amazon-xray-create-group-result
- name: CreateSamplingRuleRequest
  property_count: 2
  slug: amazon-xray-create-sampling-rule-request
- name: CreateSamplingRuleResult
  property_count: 1
  slug: amazon-xray-create-sampling-rule-result
- name: DeleteGroupRequest
  property_count: 2
  slug: amazon-xray-delete-group-request
- name: DeleteGroupResult
  property_count: 0
  slug: amazon-xray-delete-group-result
- name: DeleteResourcePolicyRequest
  property_count: 2
  slug: amazon-xray-delete-resource-policy-request
- name: DeleteResourcePolicyResult
  property_count: 0
  slug: amazon-xray-delete-resource-policy-result
- name: DeleteSamplingRuleRequest
  property_count: 2
  slug: amazon-xray-delete-sampling-rule-request
- name: DeleteSamplingRuleResult
  property_count: 1
  slug: amazon-xray-delete-sampling-rule-result
- name: GetEncryptionConfigRequest
  property_count: 0
  slug: amazon-xray-get-encryption-config-request
- name: GetEncryptionConfigResult
  property_count: 1
  slug: amazon-xray-get-encryption-config-result
- name: GetGroupRequest
  property_count: 2
  slug: amazon-xray-get-group-request
- name: GetGroupResult
  property_count: 1
  slug: amazon-xray-get-group-result
- name: GetGroupsRequest
  property_count: 1
  slug: amazon-xray-get-groups-request
- name: GetGroupsResult
  property_count: 2
  slug: amazon-xray-get-groups-result
- name: GetInsightEventsRequest
  property_count: 3
  slug: amazon-xray-get-insight-events-request
- name: GetInsightEventsResult
  property_count: 2
  slug: amazon-xray-get-insight-events-result
- name: GetInsightImpactGraphRequest
  property_count: 4
  slug: amazon-xray-get-insight-impact-graph-request
- name: GetInsightImpactGraphResult
  property_count: 7
  slug: amazon-xray-get-insight-impact-graph-result
- name: GetInsightRequest
  property_count: 1
  slug: amazon-xray-get-insight-request
- name: GetInsightResult
  property_count: 1
  slug: amazon-xray-get-insight-result
- name: GetInsightSummariesRequest
  property_count: 7
  slug: amazon-xray-get-insight-summaries-request
- name: GetInsightSummariesResult
  property_count: 2
  slug: amazon-xray-get-insight-summaries-result
- name: GetSamplingRulesRequest
  property_count: 1
  slug: amazon-xray-get-sampling-rules-request
- name: GetSamplingRulesResult
  property_count: 2
  slug: amazon-xray-get-sampling-rules-result
- name: GetSamplingStatisticSummariesRequest
  property_count: 1
  slug: amazon-xray-get-sampling-statistic-summaries-request
- name: GetSamplingStatisticSummariesResult
  property_count: 2
  slug: amazon-xray-get-sampling-statistic-summaries-result
- name: GetSamplingTargetsRequest
  property_count: 2
  slug: amazon-xray-get-sampling-targets-request
- name: GetSamplingTargetsResult
  property_count: 4
  slug: amazon-xray-get-sampling-targets-result
- name: GetServiceGraphRequest
  property_count: 5
  slug: amazon-xray-get-service-graph-request
- name: GetServiceGraphResult
  property_count: 5
  slug: amazon-xray-get-service-graph-result
- name: GetTimeSeriesServiceStatisticsRequest
  property_count: 8
  slug: amazon-xray-get-time-series-service-statistics-request
- name: GetTimeSeriesServiceStatisticsResult
  property_count: 3
  slug: amazon-xray-get-time-series-service-statistics-result
- name: GetTraceGraphRequest
  property_count: 2
  slug: amazon-xray-get-trace-graph-request
- name: GetTraceGraphResult
  property_count: 2
  slug: amazon-xray-get-trace-graph-result
- name: ListResourcePoliciesRequest
  property_count: 1
  slug: amazon-xray-list-resource-policies-request
- name: ListResourcePoliciesResult
  property_count: 2
  slug: amazon-xray-list-resource-policies-result
- name: ListRetrievedTracesResult
  property_count: 4
  slug: amazon-xray-list-retrieved-traces-result
- name: ListTagsForResourceRequest
  property_count: 2
  slug: amazon-xray-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 2
  slug: amazon-xray-list-tags-for-resource-response
- name: PutEncryptionConfigRequest
  property_count: 2
  slug: amazon-xray-put-encryption-config-request
- name: PutEncryptionConfigResult
  property_count: 1
  slug: amazon-xray-put-encryption-config-result
- name: PutResourcePolicyRequest
  property_count: 4
  slug: amazon-xray-put-resource-policy-request
- name: PutResourcePolicyResult
  property_count: 1
  slug: amazon-xray-put-resource-policy-result
- name: PutTelemetryRecordsRequest
  property_count: 4
  slug: amazon-xray-put-telemetry-records-request
- name: PutTelemetryRecordsResult
  property_count: 0
  slug: amazon-xray-put-telemetry-records-result
- name: PutTraceSegmentsRequest
  property_count: 1
  slug: amazon-xray-put-trace-segments-request
- name: PutTraceSegmentsResult
  property_count: 1
  slug: amazon-xray-put-trace-segments-result
- name: StartTraceRetrievalRequest
  property_count: 3
  slug: amazon-xray-start-trace-retrieval-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-xray-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-xray-tag-resource-response
- name: AWS X-Ray Trace
  property_count: 4
  slug: amazon-xray-trace
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-xray-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-xray-untag-resource-response
- name: UpdateGroupRequest
  property_count: 4
  slug: amazon-xray-update-group-request
- name: UpdateGroupResult
  property_count: 1
  slug: amazon-xray-update-group-result
- name: UpdateSamplingRuleRequest
  property_count: 1
  slug: amazon-xray-update-sampling-rule-request
- name: UpdateSamplingRuleResult
  property_count: 1
  slug: amazon-xray-update-sampling-rule-result
- name: AliasList
  property_count: 0
  slug: xray-alias-list
- name: AliasNames
  property_count: 0
  slug: xray-alias-names
- name: Alias
  property_count: 3
  slug: xray-alias
- name: AmazonResourceName
  property_count: 0
  slug: xray-amazon-resource-name
- name: AnnotationKey
  property_count: 0
  slug: xray-annotation-key
- name: AnnotationValue
  property_count: 3
  slug: xray-annotation-value
- name: Annotations
  property_count: 0
  slug: xray-annotations
- name: AnomalousServiceList
  property_count: 0
  slug: xray-anomalous-service-list
- name: AnomalousService
  property_count: 1
  slug: xray-anomalous-service
- name: AttributeKey
  property_count: 0
  slug: xray-attribute-key
- name: AttributeMap
  property_count: 0
  slug: xray-attribute-map
- name: AttributeValue
  property_count: 0
  slug: xray-attribute-value
- name: AvailabilityZoneDetail
  property_count: 1
  slug: xray-availability-zone-detail
- name: BackendConnectionErrors
  property_count: 6
  slug: xray-backend-connection-errors
- name: BatchGetTracesRequest
  property_count: 2
  slug: xray-batch-get-traces-request
- name: BatchGetTracesResult
  property_count: 3
  slug: xray-batch-get-traces-result
- name: Boolean
  property_count: 0
  slug: xray-boolean
- name: BorrowCount
  property_count: 0
  slug: xray-borrow-count
- name: ClientID
  property_count: 0
  slug: xray-client-id
- name: CreateGroupRequest
  property_count: 4
  slug: xray-create-group-request
- name: CreateGroupResult
  property_count: 1
  slug: xray-create-group-result
- name: CreateSamplingRuleRequest
  property_count: 2
  slug: xray-create-sampling-rule-request
- name: CreateSamplingRuleResult
  property_count: 1
  slug: xray-create-sampling-rule-result
- name: DeleteGroupRequest
  property_count: 2
  slug: xray-delete-group-request
- name: DeleteGroupResult
  property_count: 0
  slug: xray-delete-group-result
- name: DeleteResourcePolicyRequest
  property_count: 2
  slug: xray-delete-resource-policy-request
- name: DeleteResourcePolicyResult
  property_count: 0
  slug: xray-delete-resource-policy-result
- name: DeleteSamplingRuleRequest
  property_count: 2
  slug: xray-delete-sampling-rule-request
- name: DeleteSamplingRuleResult
  property_count: 1
  slug: xray-delete-sampling-rule-result
- name: Double
  property_count: 0
  slug: xray-double
- name: EC2InstanceId
  property_count: 0
  slug: xray-ec2-instance-id
- name: EdgeList
  property_count: 0
  slug: xray-edge-list
- name: Edge
  property_count: 8
  slug: xray-edge
- name: EdgeStatistics
  property_count: 5
  slug: xray-edge-statistics
- name: EncryptionConfig
  property_count: 3
  slug: xray-encryption-config
- name: EncryptionKeyId
  property_count: 0
  slug: xray-encryption-key-id
- name: EncryptionStatus
  property_count: 0
  slug: xray-encryption-status
- name: EncryptionType
  property_count: 0
  slug: xray-encryption-type
- name: EntitySelectorExpression
  property_count: 0
  slug: xray-entity-selector-expression
- name: ErrorRootCauseEntityPath
  property_count: 0
  slug: xray-error-root-cause-entity-path
- name: ErrorRootCauseEntity
  property_count: 3
  slug: xray-error-root-cause-entity
- name: ErrorRootCause
  property_count: 2
  slug: xray-error-root-cause
- name: ErrorRootCauseService
  property_count: 6
  slug: xray-error-root-cause-service
- name: ErrorRootCauseServices
  property_count: 0
  slug: xray-error-root-cause-services
- name: ErrorRootCauses
  property_count: 0
  slug: xray-error-root-causes
- name: ErrorStatistics
  property_count: 3
  slug: xray-error-statistics
- name: EventSummaryText
  property_count: 0
  slug: xray-event-summary-text
- name: FaultRootCauseEntityPath
  property_count: 0
  slug: xray-fault-root-cause-entity-path
- name: FaultRootCauseEntity
  property_count: 3
  slug: xray-fault-root-cause-entity
- name: FaultRootCause
  property_count: 2
  slug: xray-fault-root-cause
- name: FaultRootCauseService
  property_count: 6
  slug: xray-fault-root-cause-service
- name: FaultRootCauseServices
  property_count: 0
  slug: xray-fault-root-cause-services
- name: FaultRootCauses
  property_count: 0
  slug: xray-fault-root-causes
- name: FaultStatistics
  property_count: 2
  slug: xray-fault-statistics
- name: FilterExpression
  property_count: 0
  slug: xray-filter-expression
- name: FixedRate
  property_count: 0
  slug: xray-fixed-rate
- name: ForecastStatistics
  property_count: 2
  slug: xray-forecast-statistics
- name: GetEncryptionConfigRequest
  property_count: 0
  slug: xray-get-encryption-config-request
- name: GetEncryptionConfigResult
  property_count: 1
  slug: xray-get-encryption-config-result
- name: GetGroupRequest
  property_count: 2
  slug: xray-get-group-request
- name: GetGroupResult
  property_count: 1
  slug: xray-get-group-result
- name: GetGroupsNextToken
  property_count: 0
  slug: xray-get-groups-next-token
- name: GetGroupsRequest
  property_count: 1
  slug: xray-get-groups-request
- name: GetGroupsResult
  property_count: 2
  slug: xray-get-groups-result
- name: GetInsightEventsMaxResults
  property_count: 0
  slug: xray-get-insight-events-max-results
- name: GetInsightEventsRequest
  property_count: 3
  slug: xray-get-insight-events-request
- name: GetInsightEventsResult
  property_count: 2
  slug: xray-get-insight-events-result
- name: GetInsightImpactGraphRequest
  property_count: 4
  slug: xray-get-insight-impact-graph-request
- name: GetInsightImpactGraphResult
  property_count: 7
  slug: xray-get-insight-impact-graph-result
- name: GetInsightRequest
  property_count: 1
  slug: xray-get-insight-request
- name: GetInsightResult
  property_count: 1
  slug: xray-get-insight-result
- name: GetInsightSummariesMaxResults
  property_count: 0
  slug: xray-get-insight-summaries-max-results
- name: GetInsightSummariesRequest
  property_count: 7
  slug: xray-get-insight-summaries-request
- name: GetInsightSummariesResult
  property_count: 2
  slug: xray-get-insight-summaries-result
- name: GetSamplingRulesRequest
  property_count: 1
  slug: xray-get-sampling-rules-request
- name: GetSamplingRulesResult
  property_count: 2
  slug: xray-get-sampling-rules-result
- name: GetSamplingStatisticSummariesRequest
  property_count: 1
  slug: xray-get-sampling-statistic-summaries-request
- name: GetSamplingStatisticSummariesResult
  property_count: 2
  slug: xray-get-sampling-statistic-summaries-result
- name: GetSamplingTargetsRequest
  property_count: 1
  slug: xray-get-sampling-targets-request
- name: GetSamplingTargetsResult
  property_count: 3
  slug: xray-get-sampling-targets-result
- name: GetServiceGraphRequest
  property_count: 5
  slug: xray-get-service-graph-request
- name: GetServiceGraphResult
  property_count: 5
  slug: xray-get-service-graph-result
- name: GetTimeSeriesServiceStatisticsRequest
  property_count: 8
  slug: xray-get-time-series-service-statistics-request
- name: GetTimeSeriesServiceStatisticsResult
  property_count: 3
  slug: xray-get-time-series-service-statistics-result
- name: GetTraceGraphRequest
  property_count: 2
  slug: xray-get-trace-graph-request
- name: GetTraceGraphResult
  property_count: 2
  slug: xray-get-trace-graph-result
- name: GetTraceSummariesRequest
  property_count: 7
  slug: xray-get-trace-summaries-request
- name: GetTraceSummariesResult
  property_count: 4
  slug: xray-get-trace-summaries-result
- name: GroupARN
  property_count: 0
  slug: xray-group-arn
- name: GroupName
  property_count: 0
  slug: xray-group-name
- name: Group
  property_count: 4
  slug: xray-group
- name: GroupSummaryList
  property_count: 0
  slug: xray-group-summary-list
- name: GroupSummary
  property_count: 4
  slug: xray-group-summary
- name: HistogramEntry
  property_count: 2
  slug: xray-histogram-entry
- name: Histogram
  property_count: 0
  slug: xray-histogram
- name: Host
  property_count: 0
  slug: xray-host
- name: Hostname
  property_count: 0
  slug: xray-hostname
- name: HTTPMethod
  property_count: 0
  slug: xray-http-method
- name: Http
  property_count: 5
  slug: xray-http
- name: InsightCategoryList
  property_count: 0
  slug: xray-insight-category-list
- name: InsightCategory
  property_count: 0
  slug: xray-insight-category
- name: InsightEventList
  property_count: 0
  slug: xray-insight-event-list
- name: InsightEvent
  property_count: 5
  slug: xray-insight-event
- name: InsightId
  property_count: 0
  slug: xray-insight-id
- name: InsightImpactGraphEdgeList
  property_count: 0
  slug: xray-insight-impact-graph-edge-list
- name: InsightImpactGraphEdge
  property_count: 1
  slug: xray-insight-impact-graph-edge
- name: InsightImpactGraphServiceList
  property_count: 0
  slug: xray-insight-impact-graph-service-list
- name: InsightImpactGraphService
  property_count: 6
  slug: xray-insight-impact-graph-service
- name: Insight
  property_count: 12
  slug: xray-insight
- name: InsightStateList
  property_count: 0
  slug: xray-insight-state-list
- name: InsightState
  property_count: 0
  slug: xray-insight-state
- name: InsightSummaryList
  property_count: 0
  slug: xray-insight-summary-list
- name: InsightSummary
  property_count: 13
  slug: xray-insight-summary
- name: InsightSummaryText
  property_count: 0
  slug: xray-insight-summary-text
- name: InsightsConfiguration
  property_count: 2
  slug: xray-insights-configuration
- name: InstanceIdDetail
  property_count: 1
  slug: xray-instance-id-detail
- name: Integer
  property_count: 0
  slug: xray-integer
- name: InvalidPolicyRevisionIdException
  property_count: 0
  slug: xray-invalid-policy-revision-id-exception
- name: InvalidRequestException
  property_count: 0
  slug: xray-invalid-request-exception
- name: ListResourcePoliciesRequest
  property_count: 1
  slug: xray-list-resource-policies-request
- name: ListResourcePoliciesResult
  property_count: 2
  slug: xray-list-resource-policies-result
- name: ListTagsForResourceRequest
  property_count: 2
  slug: xray-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 2
  slug: xray-list-tags-for-resource-response
- name: LockoutPreventionException
  property_count: 0
  slug: xray-lockout-prevention-exception
- name: MalformedPolicyDocumentException
  property_count: 0
  slug: xray-malformed-policy-document-exception
- name: NullableBoolean
  property_count: 0
  slug: xray-nullable-boolean
- name: NullableDouble
  property_count: 0
  slug: xray-nullable-double
- name: NullableInteger
  property_count: 0
  slug: xray-nullable-integer
- name: NullableLong
  property_count: 0
  slug: xray-nullable-long
- name: PolicyCountLimitExceededException
  property_count: 0
  slug: xray-policy-count-limit-exceeded-exception
- name: PolicyDocument
  property_count: 0
  slug: xray-policy-document
- name: PolicyName
  property_count: 0
  slug: xray-policy-name
- name: PolicyRevisionId
  property_count: 0
  slug: xray-policy-revision-id
- name: PolicySizeLimitExceededException
  property_count: 0
  slug: xray-policy-size-limit-exceeded-exception
- name: Priority
  property_count: 0
  slug: xray-priority
- name: PutEncryptionConfigRequest
  property_count: 2
  slug: xray-put-encryption-config-request
- name: PutEncryptionConfigResult
  property_count: 1
  slug: xray-put-encryption-config-result
- name: PutResourcePolicyRequest
  property_count: 4
  slug: xray-put-resource-policy-request
- name: PutResourcePolicyResult
  property_count: 1
  slug: xray-put-resource-policy-result
- name: PutTelemetryRecordsRequest
  property_count: 4
  slug: xray-put-telemetry-records-request
- name: PutTelemetryRecordsResult
  property_count: 0
  slug: xray-put-telemetry-records-result
- name: PutTraceSegmentsRequest
  property_count: 1
  slug: xray-put-trace-segments-request
- name: PutTraceSegmentsResult
  property_count: 1
  slug: xray-put-trace-segments-result
- name: RequestCount
  property_count: 0
  slug: xray-request-count
- name: RequestImpactStatistics
  property_count: 3
  slug: xray-request-impact-statistics
- name: ReservoirSize
  property_count: 0
  slug: xray-reservoir-size
- name: ResourceARNDetail
  property_count: 1
  slug: xray-resource-arn-detail
- name: ResourceARN
  property_count: 0
  slug: xray-resource-arn
- name: ResourceNotFoundException
  property_count: 0
  slug: xray-resource-not-found-exception
- name: ResourcePolicyList
  property_count: 0
  slug: xray-resource-policy-list
- name: ResourcePolicyNextToken
  property_count: 0
  slug: xray-resource-policy-next-token
- name: ResourcePolicy
  property_count: 4
  slug: xray-resource-policy
- name: ResponseTimeRootCauseEntityPath
  property_count: 0
  slug: xray-response-time-root-cause-entity-path
- name: ResponseTimeRootCauseEntity
  property_count: 3
  slug: xray-response-time-root-cause-entity
- name: ResponseTimeRootCause
  property_count: 2
  slug: xray-response-time-root-cause
- name: ResponseTimeRootCauseService
  property_count: 6
  slug: xray-response-time-root-cause-service
- name: ResponseTimeRootCauseServices
  property_count: 0
  slug: xray-response-time-root-cause-services
- name: ResponseTimeRootCauses
  property_count: 0
  slug: xray-response-time-root-causes
- name: RootCauseException
  property_count: 2
  slug: xray-root-cause-exception
- name: RootCauseExceptions
  property_count: 0
  slug: xray-root-cause-exceptions
- name: RuleLimitExceededException
  property_count: 0
  slug: xray-rule-limit-exceeded-exception
- name: RuleName
  property_count: 0
  slug: xray-rule-name
- name: SampledCount
  property_count: 0
  slug: xray-sampled-count
- name: SamplingRuleRecordList
  property_count: 0
  slug: xray-sampling-rule-record-list
- name: SamplingRuleRecord
  property_count: 3
  slug: xray-sampling-rule-record
- name: SamplingRule
  property_count: 13
  slug: xray-sampling-rule
- name: SamplingRuleUpdate
  property_count: 12
  slug: xray-sampling-rule-update
- name: SamplingStatisticSummaryList
  property_count: 0
  slug: xray-sampling-statistic-summary-list
- name: SamplingStatisticSummary
  property_count: 5
  slug: xray-sampling-statistic-summary
- name: SamplingStatisticsDocumentList
  property_count: 0
  slug: xray-sampling-statistics-document-list
- name: SamplingStatisticsDocument
  property_count: 6
  slug: xray-sampling-statistics-document
- name: SamplingStrategyName
  property_count: 0
  slug: xray-sampling-strategy-name
- name: SamplingStrategy
  property_count: 2
  slug: xray-sampling-strategy
- name: SamplingTargetDocumentList
  property_count: 0
  slug: xray-sampling-target-document-list
- name: SamplingTargetDocument
  property_count: 5
  slug: xray-sampling-target-document
- name: SegmentDocument
  property_count: 0
  slug: xray-segment-document
- name: SegmentId
  property_count: 0
  slug: xray-segment-id
- name: SegmentList
  property_count: 0
  slug: xray-segment-list
- name: Segment
  property_count: 2
  slug: xray-segment
- name: ServiceId
  property_count: 4
  slug: xray-service-id
- name: ServiceIds
  property_count: 0
  slug: xray-service-ids
- name: ServiceList
  property_count: 0
  slug: xray-service-list
- name: ServiceName
  property_count: 0
  slug: xray-service-name
- name: ServiceNames
  property_count: 0
  slug: xray-service-names
- name: Service
  property_count: 13
  slug: xray-service
- name: ServiceStatistics
  property_count: 5
  slug: xray-service-statistics
- name: ServiceType
  property_count: 0
  slug: xray-service-type
- name: String
  property_count: 0
  slug: xray-string
- name: TagKeyList
  property_count: 0
  slug: xray-tag-key-list
- name: TagKey
  property_count: 0
  slug: xray-tag-key
- name: TagList
  property_count: 0
  slug: xray-tag-list
- name: TagResourceRequest
  property_count: 2
  slug: xray-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: xray-tag-resource-response
- name: Tag
  property_count: 2
  slug: xray-tag
- name: TagValue
  property_count: 0
  slug: xray-tag-value
- name: TelemetryRecordList
  property_count: 0
  slug: xray-telemetry-record-list
- name: TelemetryRecord
  property_count: 6
  slug: xray-telemetry-record
- name: ThrottledException
  property_count: 0
  slug: xray-throttled-exception
- name: TimeRangeType
  property_count: 0
  slug: xray-time-range-type
- name: TimeSeriesServiceStatisticsList
  property_count: 0
  slug: xray-time-series-service-statistics-list
- name: TimeSeriesServiceStatistics
  property_count: 5
  slug: xray-time-series-service-statistics
- name: Timestamp
  property_count: 0
  slug: xray-timestamp
- name: Token
  property_count: 0
  slug: xray-token
- name: TooManyTagsException
  property_count: 0
  slug: xray-too-many-tags-exception
- name: TraceAvailabilityZones
  property_count: 0
  slug: xray-trace-availability-zones
- name: TraceIdList
  property_count: 0
  slug: xray-trace-id-list
- name: TraceId
  property_count: 0
  slug: xray-trace-id
- name: TraceInstanceIds
  property_count: 0
  slug: xray-trace-instance-ids
- name: TraceList
  property_count: 0
  slug: xray-trace-list
- name: TraceResourceARNs
  property_count: 0
  slug: xray-trace-resource-ar-ns
- name: Trace
  property_count: 4
  slug: xray-trace
- name: TraceSegmentDocumentList
  property_count: 0
  slug: xray-trace-segment-document-list
- name: TraceSegmentDocument
  property_count: 0
  slug: xray-trace-segment-document
- name: TraceSummaryList
  property_count: 0
  slug: xray-trace-summary-list
- name: TraceSummary
  property_count: 20
  slug: xray-trace-summary
- name: TraceUser
  property_count: 2
  slug: xray-trace-user
- name: TraceUsers
  property_count: 0
  slug: xray-trace-users
- name: UnprocessedStatisticsList
  property_count: 0
  slug: xray-unprocessed-statistics-list
- name: UnprocessedStatistics
  property_count: 3
  slug: xray-unprocessed-statistics
- name: UnprocessedTraceIdList
  property_count: 0
  slug: xray-unprocessed-trace-id-list
- name: UnprocessedTraceSegmentList
  property_count: 0
  slug: xray-unprocessed-trace-segment-list
- name: UnprocessedTraceSegment
  property_count: 3
  slug: xray-unprocessed-trace-segment
- name: UntagResourceRequest
  property_count: 2
  slug: xray-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: xray-untag-resource-response
- name: UpdateGroupRequest
  property_count: 4
  slug: xray-update-group-request
- name: UpdateGroupResult
  property_count: 1
  slug: xray-update-group-result
- name: UpdateSamplingRuleRequest
  property_count: 1
  slug: xray-update-sampling-rule-request
- name: UpdateSamplingRuleResult
  property_count: 1
  slug: xray-update-sampling-rule-result
- name: URLPath
  property_count: 0
  slug: xray-url-path
- name: ValueWithServiceIds
  property_count: 2
  slug: xray-value-with-service-ids
- name: ValuesWithServiceIds
  property_count: 0
  slug: xray-values-with-service-ids
- name: Version
  property_count: 0
  slug: xray-version
json_structures:
- name: Xray Alias List Structure
  property_count: 0
  slug: xray-alias-list-structure
- name: Xray Alias Names Structure
  property_count: 0
  slug: xray-alias-names-structure
- name: Xray Alias Structure
  property_count: 3
  slug: xray-alias-structure
- name: Xray Amazon Resource Name Structure
  property_count: 0
  slug: xray-amazon-resource-name-structure
- name: Xray Annotation Key Structure
  property_count: 0
  slug: xray-annotation-key-structure
- name: Xray Annotation Value Structure
  property_count: 3
  slug: xray-annotation-value-structure
- name: Xray Annotations Structure
  property_count: 0
  slug: xray-annotations-structure
- name: Xray Anomalous Service List Structure
  property_count: 0
  slug: xray-anomalous-service-list-structure
- name: Xray Anomalous Service Structure
  property_count: 1
  slug: xray-anomalous-service-structure
- name: Xray Attribute Key Structure
  property_count: 0
  slug: xray-attribute-key-structure
- name: Xray Attribute Map Structure
  property_count: 0
  slug: xray-attribute-map-structure
- name: Xray Attribute Value Structure
  property_count: 0
  slug: xray-attribute-value-structure
- name: Xray Availability Zone Detail Structure
  property_count: 1
  slug: xray-availability-zone-detail-structure
- name: Xray Backend Connection Errors Structure
  property_count: 6
  slug: xray-backend-connection-errors-structure
- name: Xray Batch Get Traces Request Structure
  property_count: 2
  slug: xray-batch-get-traces-request-structure
- name: Xray Batch Get Traces Result Structure
  property_count: 3
  slug: xray-batch-get-traces-result-structure
- name: Xray Boolean Structure
  property_count: 0
  slug: xray-boolean-structure
- name: Xray Borrow Count Structure
  property_count: 0
  slug: xray-borrow-count-structure
- name: Xray Client Id Structure
  property_count: 0
  slug: xray-client-id-structure
- name: Xray Create Group Request Structure
  property_count: 4
  slug: xray-create-group-request-structure
- name: Xray Create Group Result Structure
  property_count: 1
  slug: xray-create-group-result-structure
- name: Xray Create Sampling Rule Request Structure
  property_count: 2
  slug: xray-create-sampling-rule-request-structure
- name: Xray Create Sampling Rule Result Structure
  property_count: 1
  slug: xray-create-sampling-rule-result-structure
- name: Xray Delete Group Request Structure
  property_count: 2
  slug: xray-delete-group-request-structure
- name: Xray Delete Group Result Structure
  property_count: 0
  slug: xray-delete-group-result-structure
- name: Xray Delete Resource Policy Request Structure
  property_count: 2
  slug: xray-delete-resource-policy-request-structure
- name: Xray Delete Resource Policy Result Structure
  property_count: 0
  slug: xray-delete-resource-policy-result-structure
- name: Xray Delete Sampling Rule Request Structure
  property_count: 2
  slug: xray-delete-sampling-rule-request-structure
- name: Xray Delete Sampling Rule Result Structure
  property_count: 1
  slug: xray-delete-sampling-rule-result-structure
- name: Xray Double Structure
  property_count: 0
  slug: xray-double-structure
- name: Xray Ec2 Instance Id Structure
  property_count: 0
  slug: xray-ec2-instance-id-structure
- name: Xray Edge List Structure
  property_count: 0
  slug: xray-edge-list-structure
- name: Xray Edge Statistics Structure
  property_count: 5
  slug: xray-edge-statistics-structure
- name: Xray Edge Structure
  property_count: 8
  slug: xray-edge-structure
- name: Xray Encryption Config Structure
  property_count: 3
  slug: xray-encryption-config-structure
- name: Xray Encryption Key Id Structure
  property_count: 0
  slug: xray-encryption-key-id-structure
- name: Xray Encryption Status Structure
  property_count: 0
  slug: xray-encryption-status-structure
- name: Xray Encryption Type Structure
  property_count: 0
  slug: xray-encryption-type-structure
- name: Xray Entity Selector Expression Structure
  property_count: 0
  slug: xray-entity-selector-expression-structure
- name: Xray Error Root Cause Entity Path Structure
  property_count: 0
  slug: xray-error-root-cause-entity-path-structure
- name: Xray Error Root Cause Entity Structure
  property_count: 3
  slug: xray-error-root-cause-entity-structure
- name: Xray Error Root Cause Service Structure
  property_count: 6
  slug: xray-error-root-cause-service-structure
- name: Xray Error Root Cause Services Structure
  property_count: 0
  slug: xray-error-root-cause-services-structure
- name: Xray Error Root Cause Structure
  property_count: 2
  slug: xray-error-root-cause-structure
- name: Xray Error Root Causes Structure
  property_count: 0
  slug: xray-error-root-causes-structure
- name: Xray Error Statistics Structure
  property_count: 3
  slug: xray-error-statistics-structure
- name: Xray Event Summary Text Structure
  property_count: 0
  slug: xray-event-summary-text-structure
- name: Xray Fault Root Cause Entity Path Structure
  property_count: 0
  slug: xray-fault-root-cause-entity-path-structure
- name: Xray Fault Root Cause Entity Structure
  property_count: 3
  slug: xray-fault-root-cause-entity-structure
- name: Xray Fault Root Cause Service Structure
  property_count: 6
  slug: xray-fault-root-cause-service-structure
- name: Xray Fault Root Cause Services Structure
  property_count: 0
  slug: xray-fault-root-cause-services-structure
- name: Xray Fault Root Cause Structure
  property_count: 2
  slug: xray-fault-root-cause-structure
- name: Xray Fault Root Causes Structure
  property_count: 0
  slug: xray-fault-root-causes-structure
- name: Xray Fault Statistics Structure
  property_count: 2
  slug: xray-fault-statistics-structure
- name: Xray Filter Expression Structure
  property_count: 0
  slug: xray-filter-expression-structure
- name: Xray Fixed Rate Structure
  property_count: 0
  slug: xray-fixed-rate-structure
- name: Xray Forecast Statistics Structure
  property_count: 2
  slug: xray-forecast-statistics-structure
- name: Xray Get Encryption Config Request Structure
  property_count: 0
  slug: xray-get-encryption-config-request-structure
- name: Xray Get Encryption Config Result Structure
  property_count: 1
  slug: xray-get-encryption-config-result-structure
- name: Xray Get Group Request Structure
  property_count: 2
  slug: xray-get-group-request-structure
- name: Xray Get Group Result Structure
  property_count: 1
  slug: xray-get-group-result-structure
- name: Xray Get Groups Next Token Structure
  property_count: 0
  slug: xray-get-groups-next-token-structure
- name: Xray Get Groups Request Structure
  property_count: 1
  slug: xray-get-groups-request-structure
- name: Xray Get Groups Result Structure
  property_count: 2
  slug: xray-get-groups-result-structure
- name: Xray Get Insight Events Max Results Structure
  property_count: 0
  slug: xray-get-insight-events-max-results-structure
- name: Xray Get Insight Events Request Structure
  property_count: 3
  slug: xray-get-insight-events-request-structure
- name: Xray Get Insight Events Result Structure
  property_count: 2
  slug: xray-get-insight-events-result-structure
- name: Xray Get Insight Impact Graph Request Structure
  property_count: 4
  slug: xray-get-insight-impact-graph-request-structure
- name: Xray Get Insight Impact Graph Result Structure
  property_count: 7
  slug: xray-get-insight-impact-graph-result-structure
- name: Xray Get Insight Request Structure
  property_count: 1
  slug: xray-get-insight-request-structure
- name: Xray Get Insight Result Structure
  property_count: 1
  slug: xray-get-insight-result-structure
- name: Xray Get Insight Summaries Max Results Structure
  property_count: 0
  slug: xray-get-insight-summaries-max-results-structure
- name: Xray Get Insight Summaries Request Structure
  property_count: 7
  slug: xray-get-insight-summaries-request-structure
- name: Xray Get Insight Summaries Result Structure
  property_count: 2
  slug: xray-get-insight-summaries-result-structure
- name: Xray Get Sampling Rules Request Structure
  property_count: 1
  slug: xray-get-sampling-rules-request-structure
- name: Xray Get Sampling Rules Result Structure
  property_count: 2
  slug: xray-get-sampling-rules-result-structure
- name: Xray Get Sampling Statistic Summaries Request Structure
  property_count: 1
  slug: xray-get-sampling-statistic-summaries-request-structure
- name: Xray Get Sampling Statistic Summaries Result Structure
  property_count: 2
  slug: xray-get-sampling-statistic-summaries-result-structure
- name: Xray Get Sampling Targets Request Structure
  property_count: 1
  slug: xray-get-sampling-targets-request-structure
- name: Xray Get Sampling Targets Result Structure
  property_count: 3
  slug: xray-get-sampling-targets-result-structure
- name: Xray Get Service Graph Request Structure
  property_count: 5
  slug: xray-get-service-graph-request-structure
- name: Xray Get Service Graph Result Structure
  property_count: 5
  slug: xray-get-service-graph-result-structure
- name: Xray Get Time Series Service Statistics Request Structure
  property_count: 8
  slug: xray-get-time-series-service-statistics-request-structure
- name: Xray Get Time Series Service Statistics Result Structure
  property_count: 3
  slug: xray-get-time-series-service-statistics-result-structure
- name: Xray Get Trace Graph Request Structure
  property_count: 2
  slug: xray-get-trace-graph-request-structure
- name: Xray Get Trace Graph Result Structure
  property_count: 2
  slug: xray-get-trace-graph-result-structure
- name: Xray Get Trace Summaries Request Structure
  property_count: 7
  slug: xray-get-trace-summaries-request-structure
- name: Xray Get Trace Summaries Result Structure
  property_count: 4
  slug: xray-get-trace-summaries-result-structure
- name: Xray Group Arn Structure
  property_count: 0
  slug: xray-group-arn-structure
- name: Xray Group Name Structure
  property_count: 0
  slug: xray-group-name-structure
- name: Xray Group Structure
  property_count: 4
  slug: xray-group-structure
- name: Xray Group Summary List Structure
  property_count: 0
  slug: xray-group-summary-list-structure
- name: Xray Group Summary Structure
  property_count: 4
  slug: xray-group-summary-structure
- name: Xray Histogram Entry Structure
  property_count: 2
  slug: xray-histogram-entry-structure
- name: Xray Histogram Structure
  property_count: 0
  slug: xray-histogram-structure
- name: Xray Host Structure
  property_count: 0
  slug: xray-host-structure
- name: Xray Hostname Structure
  property_count: 0
  slug: xray-hostname-structure
- name: Xray Http Method Structure
  property_count: 0
  slug: xray-http-method-structure
- name: Xray Http Structure
  property_count: 5
  slug: xray-http-structure
- name: Xray Insight Category List Structure
  property_count: 0
  slug: xray-insight-category-list-structure
- name: Xray Insight Category Structure
  property_count: 0
  slug: xray-insight-category-structure
- name: Xray Insight Event List Structure
  property_count: 0
  slug: xray-insight-event-list-structure
- name: Xray Insight Event Structure
  property_count: 5
  slug: xray-insight-event-structure
- name: Xray Insight Id Structure
  property_count: 0
  slug: xray-insight-id-structure
- name: Xray Insight Impact Graph Edge List Structure
  property_count: 0
  slug: xray-insight-impact-graph-edge-list-structure
- name: Xray Insight Impact Graph Edge Structure
  property_count: 1
  slug: xray-insight-impact-graph-edge-structure
- name: Xray Insight Impact Graph Service List Structure
  property_count: 0
  slug: xray-insight-impact-graph-service-list-structure
- name: Xray Insight Impact Graph Service Structure
  property_count: 6
  slug: xray-insight-impact-graph-service-structure
- name: Xray Insight State List Structure
  property_count: 0
  slug: xray-insight-state-list-structure
- name: Xray Insight State Structure
  property_count: 0
  slug: xray-insight-state-structure
- name: Xray Insight Structure
  property_count: 12
  slug: xray-insight-structure
- name: Xray Insight Summary List Structure
  property_count: 0
  slug: xray-insight-summary-list-structure
- name: Xray Insight Summary Structure
  property_count: 13
  slug: xray-insight-summary-structure
- name: Xray Insight Summary Text Structure
  property_count: 0
  slug: xray-insight-summary-text-structure
- name: Xray Insights Configuration Structure
  property_count: 2
  slug: xray-insights-configuration-structure
- name: Xray Instance Id Detail Structure
  property_count: 1
  slug: xray-instance-id-detail-structure
- name: Xray Integer Structure
  property_count: 0
  slug: xray-integer-structure
- name: Xray Invalid Policy Revision Id Exception Structure
  property_count: 0
  slug: xray-invalid-policy-revision-id-exception-structure
- name: Xray Invalid Request Exception Structure
  property_count: 0
  slug: xray-invalid-request-exception-structure
- name: Xray List Resource Policies Request Structure
  property_count: 1
  slug: xray-list-resource-policies-request-structure
- name: Xray List Resource Policies Result Structure
  property_count: 2
  slug: xray-list-resource-policies-result-structure
- name: Xray List Tags For Resource Request Structure
  property_count: 2
  slug: xray-list-tags-for-resource-request-structure
- name: Xray List Tags For Resource Response Structure
  property_count: 2
  slug: xray-list-tags-for-resource-response-structure
- name: Xray Lockout Prevention Exception Structure
  property_count: 0
  slug: xray-lockout-prevention-exception-structure
- name: Xray Malformed Policy Document Exception Structure
  property_count: 0
  slug: xray-malformed-policy-document-exception-structure
- name: Xray Nullable Boolean Structure
  property_count: 0
  slug: xray-nullable-boolean-structure
- name: Xray Nullable Double Structure
  property_count: 0
  slug: xray-nullable-double-structure
- name: Xray Nullable Integer Structure
  property_count: 0
  slug: xray-nullable-integer-structure
- name: Xray Nullable Long Structure
  property_count: 0
  slug: xray-nullable-long-structure
- name: Xray Policy Count Limit Exceeded Exception Structure
  property_count: 0
  slug: xray-policy-count-limit-exceeded-exception-structure
- name: Xray Policy Document Structure
  property_count: 0
  slug: xray-policy-document-structure
- name: Xray Policy Name Structure
  property_count: 0
  slug: xray-policy-name-structure
- name: Xray Policy Revision Id Structure
  property_count: 0
  slug: xray-policy-revision-id-structure
- name: Xray Policy Size Limit Exceeded Exception Structure
  property_count: 0
  slug: xray-policy-size-limit-exceeded-exception-structure
- name: Xray Priority Structure
  property_count: 0
  slug: xray-priority-structure
- name: Xray Put Encryption Config Request Structure
  property_count: 2
  slug: xray-put-encryption-config-request-structure
- name: Xray Put Encryption Config Result Structure
  property_count: 1
  slug: xray-put-encryption-config-result-structure
- name: Xray Put Resource Policy Request Structure
  property_count: 4
  slug: xray-put-resource-policy-request-structure
- name: Xray Put Resource Policy Result Structure
  property_count: 1
  slug: xray-put-resource-policy-result-structure
- name: Xray Put Telemetry Records Request Structure
  property_count: 4
  slug: xray-put-telemetry-records-request-structure
- name: Xray Put Telemetry Records Result Structure
  property_count: 0
  slug: xray-put-telemetry-records-result-structure
- name: Xray Put Trace Segments Request Structure
  property_count: 1
  slug: xray-put-trace-segments-request-structure
- name: Xray Put Trace Segments Result Structure
  property_count: 1
  slug: xray-put-trace-segments-result-structure
- name: Xray Request Count Structure
  property_count: 0
  slug: xray-request-count-structure
- name: Xray Request Impact Statistics Structure
  property_count: 3
  slug: xray-request-impact-statistics-structure
- name: Xray Reservoir Size Structure
  property_count: 0
  slug: xray-reservoir-size-structure
- name: Xray Resource Arn Detail Structure
  property_count: 1
  slug: xray-resource-arn-detail-structure
- name: Xray Resource Arn Structure
  property_count: 0
  slug: xray-resource-arn-structure
- name: Xray Resource Not Found Exception Structure
  property_count: 0
  slug: xray-resource-not-found-exception-structure
- name: Xray Resource Policy List Structure
  property_count: 0
  slug: xray-resource-policy-list-structure
- name: Xray Resource Policy Next Token Structure
  property_count: 0
  slug: xray-resource-policy-next-token-structure
- name: Xray Resource Policy Structure
  property_count: 4
  slug: xray-resource-policy-structure
- name: Xray Response Time Root Cause Entity Path Structure
  property_count: 0
  slug: xray-response-time-root-cause-entity-path-structure
- name: Xray Response Time Root Cause Entity Structure
  property_count: 3
  slug: xray-response-time-root-cause-entity-structure
- name: Xray Response Time Root Cause Service Structure
  property_count: 6
  slug: xray-response-time-root-cause-service-structure
- name: Xray Response Time Root Cause Services Structure
  property_count: 0
  slug: xray-response-time-root-cause-services-structure
- name: Xray Response Time Root Cause Structure
  property_count: 2
  slug: xray-response-time-root-cause-structure
- name: Xray Response Time Root Causes Structure
  property_count: 0
  slug: xray-response-time-root-causes-structure
- name: Xray Root Cause Exception Structure
  property_count: 2
  slug: xray-root-cause-exception-structure
- name: Xray Root Cause Exceptions Structure
  property_count: 0
  slug: xray-root-cause-exceptions-structure
- name: Xray Rule Limit Exceeded Exception Structure
  property_count: 0
  slug: xray-rule-limit-exceeded-exception-structure
- name: Xray Rule Name Structure
  property_count: 0
  slug: xray-rule-name-structure
- name: Xray Sampled Count Structure
  property_count: 0
  slug: xray-sampled-count-structure
- name: Xray Sampling Rule Record List Structure
  property_count: 0
  slug: xray-sampling-rule-record-list-structure
- name: Xray Sampling Rule Record Structure
  property_count: 3
  slug: xray-sampling-rule-record-structure
- name: Xray Sampling Rule Structure
  property_count: 13
  slug: xray-sampling-rule-structure
- name: Xray Sampling Rule Update Structure
  property_count: 12
  slug: xray-sampling-rule-update-structure
- name: Xray Sampling Statistic Summary List Structure
  property_count: 0
  slug: xray-sampling-statistic-summary-list-structure
- name: Xray Sampling Statistic Summary Structure
  property_count: 5
  slug: xray-sampling-statistic-summary-structure
- name: Xray Sampling Statistics Document List Structure
  property_count: 0
  slug: xray-sampling-statistics-document-list-structure
- name: Xray Sampling Statistics Document Structure
  property_count: 6
  slug: xray-sampling-statistics-document-structure
- name: Xray Sampling Strategy Name Structure
  property_count: 0
  slug: xray-sampling-strategy-name-structure
- name: Xray Sampling Strategy Structure
  property_count: 2
  slug: xray-sampling-strategy-structure
- name: Xray Sampling Target Document List Structure
  property_count: 0
  slug: xray-sampling-target-document-list-structure
- name: Xray Sampling Target Document Structure
  property_count: 5
  slug: xray-sampling-target-document-structure
- name: Xray Segment Document Structure
  property_count: 0
  slug: xray-segment-document-structure
- name: Xray Segment Id Structure
  property_count: 0
  slug: xray-segment-id-structure
- name: Xray Segment List Structure
  property_count: 0
  slug: xray-segment-list-structure
- name: Xray Segment Structure
  property_count: 2
  slug: xray-segment-structure
- name: Xray Service Id Structure
  property_count: 4
  slug: xray-service-id-structure
- name: Xray Service Ids Structure
  property_count: 0
  slug: xray-service-ids-structure
- name: Xray Service List Structure
  property_count: 0
  slug: xray-service-list-structure
- name: Xray Service Name Structure
  property_count: 0
  slug: xray-service-name-structure
- name: Xray Service Names Structure
  property_count: 0
  slug: xray-service-names-structure
- name: Xray Service Statistics Structure
  property_count: 5
  slug: xray-service-statistics-structure
- name: Xray Service Structure
  property_count: 13
  slug: xray-service-structure
- name: Xray Service Type Structure
  property_count: 0
  slug: xray-service-type-structure
- name: Xray String Structure
  property_count: 0
  slug: xray-string-structure
- name: Xray Tag Key List Structure
  property_count: 0
  slug: xray-tag-key-list-structure
- name: Xray Tag Key Structure
  property_count: 0
  slug: xray-tag-key-structure
- name: Xray Tag List Structure
  property_count: 0
  slug: xray-tag-list-structure
- name: Xray Tag Resource Request Structure
  property_count: 2
  slug: xray-tag-resource-request-structure
- name: Xray Tag Resource Response Structure
  property_count: 0
  slug: xray-tag-resource-response-structure
- name: Xray Tag Structure
  property_count: 2
  slug: xray-tag-structure
- name: Xray Tag Value Structure
  property_count: 0
  slug: xray-tag-value-structure
- name: Xray Telemetry Record List Structure
  property_count: 0
  slug: xray-telemetry-record-list-structure
- name: Xray Telemetry Record Structure
  property_count: 6
  slug: xray-telemetry-record-structure
- name: Xray Throttled Exception Structure
  property_count: 0
  slug: xray-throttled-exception-structure
- name: Xray Time Range Type Structure
  property_count: 0
  slug: xray-time-range-type-structure
- name: Xray Time Series Service Statistics List Structure
  property_count: 0
  slug: xray-time-series-service-statistics-list-structure
- name: Xray Time Series Service Statistics Structure
  property_count: 5
  slug: xray-time-series-service-statistics-structure
- name: Xray Timestamp Structure
  property_count: 0
  slug: xray-timestamp-structure
- name: Xray Token Structure
  property_count: 0
  slug: xray-token-structure
- name: Xray Too Many Tags Exception Structure
  property_count: 0
  slug: xray-too-many-tags-exception-structure
- name: Xray Trace Availability Zones Structure
  property_count: 0
  slug: xray-trace-availability-zones-structure
- name: Xray Trace Id List Structure
  property_count: 0
  slug: xray-trace-id-list-structure
- name: Xray Trace Id Structure
  property_count: 0
  slug: xray-trace-id-structure
- name: Xray Trace Instance Ids Structure
  property_count: 0
  slug: xray-trace-instance-ids-structure
- name: Xray Trace List Structure
  property_count: 0
  slug: xray-trace-list-structure
- name: Xray Trace Resource Ar Ns Structure
  property_count: 0
  slug: xray-trace-resource-ar-ns-structure
- name: Xray Trace Segment Document List Structure
  property_count: 0
  slug: xray-trace-segment-document-list-structure
- name: Xray Trace Segment Document Structure
  property_count: 0
  slug: xray-trace-segment-document-structure
- name: Xray Trace Structure
  property_count: 4
  slug: xray-trace-structure
- name: Xray Trace Summary List Structure
  property_count: 0
  slug: xray-trace-summary-list-structure
- name: Xray Trace Summary Structure
  property_count: 20
  slug: xray-trace-summary-structure
- name: Xray Trace User Structure
  property_count: 2
  slug: xray-trace-user-structure
- name: Xray Trace Users Structure
  property_count: 0
  slug: xray-trace-users-structure
- name: Xray Unprocessed Statistics List Structure
  property_count: 0
  slug: xray-unprocessed-statistics-list-structure
- name: Xray Unprocessed Statistics Structure
  property_count: 3
  slug: xray-unprocessed-statistics-structure
- name: Xray Unprocessed Trace Id List Structure
  property_count: 0
  slug: xray-unprocessed-trace-id-list-structure
- name: Xray Unprocessed Trace Segment List Structure
  property_count: 0
  slug: xray-unprocessed-trace-segment-list-structure
- name: Xray Unprocessed Trace Segment Structure
  property_count: 3
  slug: xray-unprocessed-trace-segment-structure
- name: Xray Untag Resource Request Structure
  property_count: 2
  slug: xray-untag-resource-request-structure
- name: Xray Untag Resource Response Structure
  property_count: 0
  slug: xray-untag-resource-response-structure
- name: Xray Update Group Request Structure
  property_count: 4
  slug: xray-update-group-request-structure
- name: Xray Update Group Result Structure
  property_count: 1
  slug: xray-update-group-result-structure
- name: Xray Update Sampling Rule Request Structure
  property_count: 1
  slug: xray-update-sampling-rule-request-structure
- name: Xray Update Sampling Rule Result Structure
  property_count: 1
  slug: xray-update-sampling-rule-result-structure
- name: Xray Url Path Structure
  property_count: 0
  slug: xray-url-path-structure
- name: Xray Value With Service Ids Structure
  property_count: 2
  slug: xray-value-with-service-ids-structure
- name: Xray Values With Service Ids Structure
  property_count: 0
  slug: xray-values-with-service-ids-structure
- name: Xray Version Structure
  property_count: 0
  slug: xray-version-structure
jsonld:
- class_count: 108
  name: Amazon Xray Context
  property_count: 164
  slug: amazon-xray-context
layout: provider
modified: '2026-05-19'
name: Amazon X-Ray
nav: Providers
network: true
overview: 'Amazon X-Ray is listed with 32 APIs on the [APIs.io](https://apis.io/) network, including CreateGroup API, CreateSamplingRule API, DeleteResourcePolicy API, and 29 more. Tagged areas include Application Performance, Amazon Web Services, Debugging, Developer Tools, and Distributed Tracing.


  The Amazon X-Ray catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon X-Ray''s developer surface includes changelog, pricing, getting-started guide, authentication, developer portal, documentation, support, and 52 more developer resources.'
plans:
- name: Amazon X-Ray Plans Pricing
  plan_count: 3
  slug: amazon-xray-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Amazon X-Ray Rate Limits
  slug: amazon-xray-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon X-Ray — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-xray-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Amazon X-Ray API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: amazon-xray-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Amazon X-Ray API Rules
  rule_count: 20
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 10
  slug: amazon-xray-spectral-rules
score:
  band: exemplar
  composite: 73.5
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
    base: 70.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.47
  coverage:
    artifact_dirs: 47
    catalog_earned: 75.0
    catalog_earned_first_party: 0.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 84.6
    developer_ergonomics: 72.7
    discoverability: 91.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 32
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-xray/amazon-xray-2026-06-20T171851.png
security:
- kind: authentication
  name: Amazon X-Ray Authentication
  slug: amazon-xray-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon X-Ray Domain Security
  slug: amazon-xray-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon X-Ray Vulnerability Disclosure
  slug: amazon-xray-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon X-Ray Trust Center
  slug: amazon-xray-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: analyze-traces
  slug: amazon-xray-analyze-traces
  url: https://artifacts.apis.io/amazon-xray/skills/amazon-xray-analyze-traces.md
- name: manage-sampling-rules
  slug: amazon-xray-manage-sampling-rules
  url: https://artifacts.apis.io/amazon-xray/skills/amazon-xray-manage-sampling-rules.md
slug: amazon-xray
tags:
- Application Performance
- Amazon Web Services
- Debugging
- Developer Tools
- Distributed Tracing
- Monitoring
- Observability
use_cases:
- description: Trace requests across microservices to identify which service is causing latency or errors in distributed applications.
  name: Microservices Debugging
- description: Monitor Lambda function execution chains and identify cold start impacts and downstream service bottlenecks.
  name: Serverless Application Monitoring
- description: Use trace data and service maps to identify and eliminate performance bottlenecks in production applications.
  name: Performance Optimization
- description: Drill into traces to understand the exact call chain that caused an error or latency spike.
  name: Root Cause Analysis
- description: Track end-to-end latency and error rates across services to ensure application SLAs are being met.
  name: SLA Compliance Monitoring
website: https://aws.amazon.com/xray/
---
