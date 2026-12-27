---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 3
  name: CloudFront Agentic Access
  operation_count: 174
  slug: cloudfront-agentic-access
  summary_line: 174 operations · 89 acting · 3 human-in-the-loop
api_count: 34
apis:
- description: The AWS CloudFront REST API exposes operations for managing distributions (CreateDistribution, GetDistribution, UpdateDistribution, DeleteDistribution, ListDistributions), origins, cache policies, inv
  name: AWS CloudFront API (canonical)
  slug: canonical
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The CachePolicies API from CloudFront — 2 operation(s) for cachepolicies.
  name: CloudFront CachePolicies API
  phrasing_intents:
  - id: CreateCachePolicy
    intent: Create a cache policy
    question: How do I define my own caching rules, like TTLs and cache keys?
  - id: ListCachePolicies
    intent: List cache policies
    question: Which cache policies are available to attach to my distributions?
  - id: DeleteCachePolicy
    intent: Delete a cache policy
    question: How do I remove a custom cache policy I don't use anymore?
  - id: GetCachePolicy
    intent: Get a cache policy
    question: What TTLs and cache key settings does a specific cache policy use?
  phrasing_ops: 4
  slug: cloudfront-cachepolicies-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Distributions API from CloudFront — 3 operation(s) for distributions.
  name: CloudFront Distributions API
  phrasing_intents:
  - id: CreateDistribution
    intent: Create a CloudFront distribution
    question: How do I set up a new CloudFront distribution in front of my origin?
  - id: ListDistributions
    intent: List CloudFront distributions
    question: Which CloudFront distributions exist in my AWS account?
  - id: DeleteDistribution
    intent: Delete a CloudFront distribution
    question: How do I permanently remove a CloudFront distribution I no longer need?
  - id: GetDistribution
    intent: Get a distribution's details and status
    question: Has my distribution finished deploying, or is it still in progress?
  - id: GetDistributionConfig
    intent: Get a distribution's configuration
    question: Where do I read just the configuration settings of a distribution before editing them?
  - id: UpdateDistribution
    intent: Update a distribution's configuration
    question: How do I change the settings of an existing CloudFront distribution?
  phrasing_ops: 6
  slug: cloudfront-distributions-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Functions API from CloudFront — 2 operation(s) for functions.
  name: CloudFront Functions API
  phrasing_intents:
  - id: CreateFunction
    intent: Create a CloudFront Function
    question: How do I write a new lightweight function that runs at the edge?
  - id: ListFunctions
    intent: List CloudFront Functions
    question: Which CloudFront Functions have I written in this account?
  - id: DeleteFunction
    intent: Delete a CloudFront Function
    question: How do I remove a CloudFront Function I no longer need?
  - id: GetFunction
    intent: Describe a CloudFront Function
    question: What stage and status is a particular CloudFront Function in?
  phrasing_ops: 4
  slug: cloudfront-functions-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Invalidations API from CloudFront — 2 operation(s) for invalidations.
  name: CloudFront Invalidations API
  phrasing_intents:
  - id: CreateInvalidation
    intent: Invalidate cached content on a distribution
    question: How do I clear cached files from CloudFront after deploying new content?
  - id: ListInvalidations
    intent: List a distribution's cache invalidations
    question: Which cache invalidations have been run on my distribution?
  - id: GetInvalidation
    intent: Check the status of a cache invalidation
    question: Has my cache invalidation finished yet?
  phrasing_ops: 3
  slug: cloudfront-invalidations-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The OriginAccessControl API from CloudFront — 2 operation(s) for originaccesscontrol.
  name: CloudFront OriginAccessControl API
  phrasing_intents:
  - id: CreateOriginAccessControl
    intent: Create an origin access control
    question: How do I lock down my S3 bucket so only CloudFront can read it?
  - id: ListOriginAccessControls
    intent: List origin access controls
    question: Which origin access controls have I set up for my S3 origins?
  - id: DeleteOriginAccessControl
    intent: Delete an origin access control
    question: How do I remove an origin access control I'm no longer using?
  - id: GetOriginAccessControl
    intent: Get an origin access control
    question: What signing behavior does a specific origin access control use?
  phrasing_ops: 4
  slug: cloudfront-originaccesscontrol-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Public Keys API from CloudFront — 1 operation(s) for public keys.
  name: CloudFront Public Keys API
  phrasing_intents:
  - id: CreatePublicKey
    intent: Upload a public key for signed URLs
    question: How do I upload a public key so CloudFront can verify signed URLs?
  - id: ListPublicKeys
    intent: List public keys for signed URLs
    question: Which public keys have I uploaded for signed URLs and cookies?
  phrasing_ops: 2
  slug: cloudfront-public-keys-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Anycast Ip List API from CloudFront — 2 operation(s) for anycast ip list.
  name: CloudFront Anycast Ip List API
  phrasing_intents:
  - id: CreateAnycastIpList
    intent: Create an anycast IP list
    question: How do I create an anycast IP list for my CloudFront distribution?
  - id: ListAnycastIpLists
    intent: List anycast IP lists
    question: Which anycast IP lists do I have in CloudFront?
  - id: DeleteAnycastIpList
    intent: Delete an anycast IP list
    question: How do I delete an anycast IP list I no longer need?
  - id: GetAnycastIpList
    intent: Get an anycast IP list
    question: What IP addresses does a particular anycast IP list contain?
  - id: UpdateAnycastIpList
    intent: Update an anycast IP list
    question: How do I change the IP version of an existing anycast IP list?
  phrasing_ops: 5
  slug: cloudfront-anycast-ip-list-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Cache Policy API from CloudFront — 3 operation(s) for cache policy.
  name: CloudFront Cache Policy API
  phrasing_intents:
  - id: UpdateCachePolicy
    intent: Update a cache policy
    question: How do I change the minimum TTL on an existing cache policy?
  - id: GetCachePolicyConfig
    intent: Get a cache policy's configuration
    question: What are the settings of a given cache policy?
  phrasing_ops: 2
  slug: cloudfront-cache-policy-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Conflicting Alias API from CloudFront — 1 operation(s) for conflicting alias.
  name: CloudFront Conflicting Alias API
  phrasing_intents:
  - id: ListConflictingAliases
    intent: List aliases conflicting with a domain
    question: Which standard distributions share a custom domain with the one I'm adding?
  phrasing_ops: 1
  slug: cloudfront-conflicting-alias-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Connection Function API from CloudFront — 7 operation(s) for connection function.
  name: CloudFront Connection Function API
  phrasing_intents:
  - id: CreateConnectionFunction
    intent: Create a connection function
    question: How do I create a connection function for a custom connection?
  - id: DeleteConnectionFunction
    intent: Delete a connection function
    question: How do I delete a connection function I no longer use?
  - id: UpdateConnectionFunction
    intent: Update a connection function
    question: How do I change the code of an existing connection function?
  - id: GetConnectionFunction
    intent: Get a connection function
    question: How do I fetch a connection function by its identifier?
  - id: ListConnectionFunctions
    intent: List connection functions
    question: Which connection functions exist in my account?
  - id: DescribeConnectionFunction
    intent: Describe a connection function
    question: What does a connection function's configuration look like?
  - id: PublishConnectionFunction
    intent: Publish a connection function
    question: How do I publish a connection function so it can be used?
  - id: TestConnectionFunction
    intent: Test a connection function
    question: How do I test a connection function against a connection object before publishing?
  phrasing_ops: 8
  slug: cloudfront-connection-function-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Connection Group API from CloudFront — 4 operation(s) for connection group.
  name: CloudFront Connection Group API
  phrasing_intents:
  - id: CreateConnectionGroup
    intent: Create a connection group
    question: How do I create a connection group for my CloudFront account?
  - id: GetConnectionGroupByRoutingEndpoint
    intent: Look up a connection group by routing endpoint
    question: Which CloudFront connection group serves a given routing endpoint?
  - id: DeleteConnectionGroup
    intent: Delete a connection group
    question: How do I delete a connection group?
  - id: UpdateConnectionGroup
    intent: Update a connection group
    question: How do I change the Anycast IP list a connection group uses?
  - id: GetConnectionGroup
    intent: Get a connection group
    question: How do I look up a connection group by its ID, name or ARN?
  - id: ListConnectionGroups
    intent: List connection groups
    question: Which connection groups exist in my account?
  phrasing_ops: 6
  slug: cloudfront-connection-group-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Continuous Deployment Policy API from CloudFront — 3 operation(s) for continuous deployment policy.
  name: CloudFront Continuous Deployment Policy API
  phrasing_intents:
  - id: CreateContinuousDeploymentPolicy
    intent: Create a continuous deployment policy
    question: How do I send traffic to a staging distribution for a custom domain?
  - id: ListContinuousDeploymentPolicies
    intent: List continuous deployment policies
    question: Which continuous deployment policies exist in my CloudFront account?
  - id: DeleteContinuousDeploymentPolicy
    intent: Delete a continuous deployment policy
    question: Can I delete a continuous deployment policy that's still attached to a distribution?
  - id: GetContinuousDeploymentPolicy
    intent: Get a continuous deployment policy
    question: When was a continuous deployment policy last modified?
  - id: UpdateContinuousDeploymentPolicy
    intent: Update a continuous deployment policy
    question: How do I change the traffic split of an existing continuous deployment policy?
  - id: GetContinuousDeploymentPolicyConfig
    intent: Get a continuous deployment policy's config
    question: What traffic split does a continuous deployment policy use?
  phrasing_ops: 6
  slug: cloudfront-continuous-deployment-policy-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Delete Resource Policy API from CloudFront — 1 operation(s) for delete resource policy.
  name: CloudFront Delete Resource Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a resource policy
    question: How do I remove the resource policy from a CloudFront resource?
  phrasing_ops: 1
  slug: cloudfront-delete-resource-policy-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Distribution Tenant API from CloudFront — 9 operation(s) for distribution tenant.
  name: CloudFront Distribution Tenant API
  phrasing_intents:
  - id: CreateDistributionTenant
    intent: Create a distribution tenant
    question: How do I create a distribution tenant for a multi-tenant distribution?
  - id: GetDistributionTenantByDomain
    intent: Look up a distribution tenant by domain
    question: Which distribution tenant serves a given domain?
  - id: DeleteDistributionTenant
    intent: Delete a distribution tenant
    question: Why can't I delete a distribution tenant that is still enabled?
  - id: UpdateDistributionTenant
    intent: Update a distribution tenant
    question: How do I change the domains of an existing distribution tenant?
  - id: GetDistributionTenant
    intent: Get a distribution tenant
    question: What domains and settings does a distribution tenant have?
  - id: ListDistributionTenants
    intent: List distribution tenants
    question: Which distribution tenants exist in my account?
  - id: AssociateDistributionTenantWebACL
    intent: Associate a WAF web ACL with a tenant
    question: How do I protect a distribution tenant with a WAF web ACL?
  - id: CreateInvalidationForDistributionTenant
    intent: Invalidate files on a distribution tenant
    question: How do I purge cached files from a distribution tenant?
  phrasing_ops: 12
  slug: cloudfront-distribution-tenant-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Domain Association API from CloudFront — 1 operation(s) for domain association.
  name: CloudFront Domain Association API
  phrasing_intents:
  - id: UpdateDomainAssociation
    intent: Move a domain association to another distribution
    question: How do I move a domain from one standard distribution to another?
  phrasing_ops: 1
  slug: cloudfront-domain-association-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Domain Conflicts API from CloudFront — 1 operation(s) for domain conflicts.
  name: CloudFront Domain Conflicts API
  phrasing_intents:
  - id: ListDomainConflicts
    intent: Check a domain for conflicts
    question: Is a domain already in use by another distribution?
  phrasing_ops: 1
  slug: cloudfront-domain-conflicts-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Field Level Encryption API from CloudFront — 3 operation(s) for field level encryption.
  name: CloudFront Field Level Encryption API
  phrasing_intents:
  - id: CreateFieldLevelEncryptionConfig
    intent: Create a field-level encryption config
    question: How do I set up field-level encryption for sensitive form fields?
  - id: ListFieldLevelEncryptionConfigs
    intent: List field-level encryption configs
    question: Which field-level encryption configurations exist for my CloudFront account?
  - id: DeleteFieldLevelEncryptionConfig
    intent: Delete a field-level encryption config
    question: How do I remove a field-level encryption configuration?
  - id: GetFieldLevelEncryption
    intent: Get field-level encryption config info
    question: What does a field-level encryption configuration contain?
  - id: GetFieldLevelEncryptionConfig
    intent: Get a field-level encryption config's profile settings
    question: Where do I see the query arg and content type profiles of a field-level encryption config?
  - id: UpdateFieldLevelEncryptionConfig
    intent: Update a field-level encryption config
    question: How do I update the configuration of an existing field-level encryption config?
  phrasing_ops: 6
  slug: cloudfront-field-level-encryption-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Field Level Encryption Profile API from CloudFront — 3 operation(s) for field level encryption profile.
  name: CloudFront Field Level Encryption Profile API
  phrasing_intents:
  - id: CreateFieldLevelEncryptionProfile
    intent: Create a field-level encryption profile
    question: How do I create a field-level encryption profile for sensitive data?
  - id: ListFieldLevelEncryptionProfiles
    intent: List field-level encryption profiles
    question: Which field-level encryption profiles exist in my CloudFront account?
  - id: DeleteFieldLevelEncryptionProfile
    intent: Delete a field-level encryption profile
    question: How do I remove a field-level encryption profile?
  - id: GetFieldLevelEncryptionProfile
    intent: Get a field-level encryption profile
    question: What are the details of a field-level encryption profile?
  - id: GetFieldLevelEncryptionProfileConfig
    intent: Get a field-level encryption profile's config
    question: Can I retrieve the configuration of a field-level encryption profile?
  - id: UpdateFieldLevelEncryptionProfile
    intent: Update a field-level encryption profile
    question: How do I change the encryption entities on a field-level encryption profile?
  phrasing_ops: 6
  slug: cloudfront-field-level-encryption-profile-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Get Resource Policy API from CloudFront — 1 operation(s) for get resource policy.
  name: CloudFront Get Resource Policy API
  phrasing_intents:
  - id: GetResourcePolicy
    intent: Get the resource policy for a shared CloudFront resource
    question: What resource policy is attached to a CloudFront resource I own and share?
  phrasing_ops: 1
  slug: cloudfront-get-resource-policy-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Key Group API from CloudFront — 3 operation(s) for key group.
  name: CloudFront Key Group API
  phrasing_intents:
  - id: CreateKeyGroup
    intent: Create a key group for signed URLs
    question: How do I create a key group so signed URLs can verify the signature?
  - id: ListKeyGroups
    intent: List key groups
    question: Which key groups are configured for signed URLs in my distributions?
  - id: DeleteKeyGroup
    intent: Delete a key group
    question: How do I delete a key group that no distribution references?
  - id: GetKeyGroup
    intent: Get a key group
    question: Which public keys are in a given key group?
  - id: UpdateKeyGroup
    intent: Update a key group
    question: How do I add another public key to an existing key group?
  - id: GetKeyGroupConfig
    intent: Get a key group's configuration
    question: What's the configuration of a key group?
  phrasing_ops: 6
  slug: cloudfront-key-group-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Key Value Store API from CloudFront — 2 operation(s) for key value store.
  name: CloudFront Key Value Store API
  phrasing_intents:
  - id: CreateKeyValueStore
    intent: Create a key-value store
    question: How do I create a new key-value store for storing cache data?
  - id: ListKeyValueStores
    intent: List key-value stores
    question: Which key-value stores exist in my CloudFront account?
  - id: DeleteKeyValueStore
    intent: Delete a key-value store
    question: How do I delete a key-value store I no longer use?
  - id: DescribeKeyValueStore
    intent: Describe a key-value store by name
    question: What is the configuration of a key-value store by its name?
  - id: UpdateKeyValueStore
    intent: Update a key-value store's comment
    question: How do I change the comment on an existing key-value store?
  - id: DescribeKeyValueStore
    intent: Describe a key-value store by ARN
    question: Can I look up a key-value store using its ARN?
  phrasing_ops: 6
  slug: cloudfront-key-value-store-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Managed Certificate API from CloudFront — 1 operation(s) for managed certificate.
  name: CloudFront Managed Certificate API
  phrasing_intents:
  - id: GetManagedCertificateDetails
    intent: Get a CloudFront managed certificate
    question: How do I look up a managed certificate CloudFront uses for a domain?
  phrasing_ops: 1
  slug: cloudfront-managed-certificate-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Origin Access Identity API from CloudFront — 3 operation(s) for origin access identity.
  name: CloudFront Origin Access Identity API
  phrasing_intents:
  - id: CreateCloudFrontOriginAccessIdentity
    intent: Create an origin access identity
    question: How do I create an origin access identity so CloudFront can access my S3 bucket?
  - id: ListCloudFrontOriginAccessIdentities
    intent: List origin access identities
    question: Which origin access identities exist for my CloudFront distribution?
  - id: DeleteCloudFrontOriginAccessIdentity
    intent: Delete an origin access identity
    question: How do I delete an origin access identity I no longer use?
  - id: GetCloudFrontOriginAccessIdentity
    intent: Get an origin access identity
    question: What is the current state of one origin access identity?
  - id: GetCloudFrontOriginAccessIdentityConfig
    intent: Get an origin access identity's config
    question: What configuration does an origin access identity have?
  - id: UpdateCloudFrontOriginAccessIdentity
    intent: Update an origin access identity
    question: How do I change the comment on an existing origin access identity?
  phrasing_ops: 6
  slug: cloudfront-origin-access-identity-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Origin Request Policy API from CloudFront — 3 operation(s) for origin request policy.
  name: CloudFront Origin Request Policy API
  phrasing_intents:
  - id: CreateOriginRequestPolicy
    intent: Create an origin request policy
    question: How do I create a policy that forwards certain cookies and headers to my origin?
  - id: ListOriginRequestPolicies
    intent: List origin request policies
    question: Which origin request policies have I created in CloudFront?
  - id: DeleteOriginRequestPolicy
    intent: Delete an origin request policy
    question: Can I delete an origin request policy that is still attached to a cache behavior?
  - id: GetOriginRequestPolicy
    intent: Get an origin request policy
    question: What headers, cookies and query strings does a given origin request policy include?
  - id: UpdateOriginRequestPolicy
    intent: Update an origin request policy
    question: How do I change which headers an existing origin request policy forwards?
  - id: GetOriginRequestPolicyConfig
    intent: Get an origin request policy's configuration
    question: What exactly does an origin request policy forward to my origin?
  phrasing_ops: 6
  slug: cloudfront-origin-request-policy-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Put Resource Policy API from CloudFront — 1 operation(s) for put resource policy.
  name: CloudFront Put Resource Policy API
  phrasing_intents:
  - id: PutResourcePolicy
    intent: Create a resource control policy
    question: How do I restrict who can access a CloudFront distribution or function?
  phrasing_ops: 1
  slug: cloudfront-put-resource-policy-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Realtime Log Config API from CloudFront — 3 operation(s) for realtime log config.
  name: CloudFront Realtime Log Config API
  phrasing_intents:
  - id: CreateRealtimeLogConfig
    intent: Create a real-time log configuration
    question: How do I send real-time log data to a Kinesis stream?
  - id: ListRealtimeLogConfigs
    intent: List real-time log configurations
    question: Which real-time log configurations are set up for my CloudFront distributions?
  - id: UpdateRealtimeLogConfig
    intent: Update a real-time log configuration
    question: How do I change the sampling rate of an existing real-time log config?
  - id: DeleteRealtimeLogConfig
    intent: Delete a real-time log configuration
    question: How do I remove a real-time log config I no longer use?
  - id: GetRealtimeLogConfig
    intent: Get a real-time log configuration
    question: What fields and sampling rate does a specific real-time log config use?
  phrasing_ops: 5
  slug: cloudfront-realtime-log-config-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Response Headers Policy API from CloudFront — 3 operation(s) for response headers policy.
  name: CloudFront Response Headers Policy API
  phrasing_intents:
  - id: CreateResponseHeadersPolicy
    intent: Create a response headers policy
    question: How do I add a custom set of response headers to my CloudFront distribution?
  - id: ListResponseHeadersPolicies
    intent: List response headers policies
    question: Which response headers policies exist in my CloudFront account?
  - id: DeleteResponseHeadersPolicy
    intent: Delete a response headers policy
    question: How do I remove a response headers policy I no longer use?
  - id: GetResponseHeadersPolicy
    intent: Get a response headers policy
    question: What does a particular response headers policy contain?
  - id: UpdateResponseHeadersPolicy
    intent: Update a response headers policy
    question: How do I change the headers a response headers policy adds?
  - id: GetResponseHeadersPolicyConfig
    intent: Get a response headers policy's configuration
    question: What headers does a response headers policy actually add or remove?
  phrasing_ops: 6
  slug: cloudfront-response-headers-policy-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Streaming Distribution API from CloudFront — 3 operation(s) for streaming distribution.
  name: CloudFront Streaming Distribution API
  phrasing_intents:
  - id: CreateStreamingDistribution
    intent: Create an RTMP streaming distribution
    question: How do I stream video over RTMP with CloudFront?
  - id: ListStreamingDistributions
    intent: List RTMP streaming distributions
    question: Which RTMP streaming distributions do I have?
  - id: CreateStreamingDistributionWithTags
    intent: Create an RTMP distribution with tags
    question: Can I tag an RTMP streaming distribution when I create it?
  - id: DeleteStreamingDistribution
    intent: Delete an RTMP streaming distribution
    question: How do I delete an RTMP streaming distribution?
  - id: GetStreamingDistribution
    intent: Get an RTMP streaming distribution
    question: What is the current state of my RTMP streaming distribution?
  - id: GetStreamingDistributionConfig
    intent: Get an RTMP distribution's configuration
    question: What origin and trusted signers does my RTMP distribution use?
  - id: UpdateStreamingDistribution
    intent: Update a streaming distribution
    question: How do I change the settings of an existing CloudFront streaming distribution?
  phrasing_ops: 7
  slug: cloudfront-streaming-distribution-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Tagging API from CloudFront — 1 operation(s) for tagging.
  name: CloudFront Tagging API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a CloudFront resource
    question: What tags are attached to a CloudFront distribution?
  - id: TagResource
    intent: Tag a CloudFront resource
    question: How do I add tags to a CloudFront distribution?
  - id: UntagResource
    intent: Remove tags from a CloudFront resource
    question: How do I remove tags from a CloudFront distribution?
  phrasing_ops: 3
  slug: cloudfront-tagging-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Trust Store API from CloudFront — 4 operation(s) for trust store.
  name: CloudFront Trust Store API
  phrasing_intents:
  - id: CreateTrustStore
    intent: Create a trust store
    question: How do I create a trust store for client certificate verification?
  - id: DeleteTrustStore
    intent: Delete a trust store
    question: How do I delete a trust store I no longer use?
  - id: UpdateTrustStore
    intent: Update a trust store
    question: How do I rotate the certificate bundle in an existing trust store?
  - id: GetTrustStore
    intent: Get a trust store
    question: What CA certificates are in a given trust store?
  - id: ListTrustStores
    intent: List trust stores
    question: Which trust stores exist in my account?
  phrasing_ops: 5
  slug: cloudfront-trust-store-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Verify Dns Configuration API from CloudFront — 1 operation(s) for verify dns configuration.
  name: CloudFront Verify Dns Configuration API
  phrasing_intents:
  - id: VerifyDnsConfiguration
    intent: Verify a domain's DNS configuration
    question: Is my domain name pointing to the right CloudFront endpoint?
  phrasing_ops: 1
  slug: cloudfront-verify-dns-configuration-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Vpc Origin API from CloudFront — 2 operation(s) for vpc origin.
  name: CloudFront Vpc Origin API
  phrasing_intents:
  - id: CreateVpcOrigin
    intent: Create a VPC origin
    question: How do I connect CloudFront to a VPC endpoint?
  - id: ListVpcOrigins
    intent: List VPC origins
    question: Which VPC origins are configured in my CloudFront account?
  - id: DeleteVpcOrigin
    intent: Delete a VPC origin
    question: How do I remove a VPC origin from CloudFront?
  - id: GetVpcOrigin
    intent: Get a VPC origin
    question: What endpoint and ports does a VPC origin use?
  - id: UpdateVpcOrigin
    intent: Update a VPC origin endpoint
    question: How do I change the HTTP and HTTPS ports on a VPC origin?
  phrasing_ops: 5
  slug: cloudfront-vpc-origin-api
- baseURL: https://cloudfront.amazonaws.com
  baseurl_source: declared
  description: The Keys API from CloudFront — 2 operation(s) for keys.
  name: CloudFront Keys API
  phrasing_intents:
  - id: DeleteKey
    intent: Delete a key-value pair
    question: How do I remove a key and its value from a key-value store?
  - id: GetKey
    intent: Get a key-value pair from a key-value store
    question: How do I read a single value from a key-value store by key?
  - id: PutKey
    intent: Put or replace a key-value pair
    question: How do I store a value under a key in a key-value store?
  - id: ListKeys
    intent: List key-value pairs in a key-value store
    question: Which keys and values are stored in a key-value store?
  - id: UpdateKeys
    intent: Put and delete several key-value pairs at once
    question: Can I put and delete many keys in one request?
  phrasing_ops: 5
  slug: cloudfront-keys-api
artifact_total: 205
collections:
- collection_type: open
  name: Amazon CloudFront CachePolicies API
  slug: open-cloudfront-cachepolicies-api
- collection_type: open
  name: Amazon CloudFront CachePolicies Distributions API
  slug: open-cloudfront-distributions-api
- collection_type: open
  name: Amazon CloudFront CachePolicies Functions API
  slug: open-cloudfront-functions-api
- collection_type: open
  name: Amazon CloudFront CachePolicies Invalidations API
  slug: open-cloudfront-invalidations-api
- collection_type: open
  name: Amazon CloudFront CachePolicies OriginAccessControl API
  slug: open-cloudfront-originaccesscontrol-api
- collection_type: open
  name: Amazon CloudFront CachePolicies PublicKeys API
  slug: open-cloudfront-publickeys-api
- collection_type: open
  name: Amazon CloudFront API
  slug: open-cloudfront
common:
- group: agent
  href: https://artifacts.apis.io/cloudfront/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/cloudfront/finops/cloudfront-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudfront-finops.yml
- group: design
  href: https://artifacts.apis.io/cloudfront/rules/cloudfront-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudfront-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudfront/json-ld/cloudfront-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudfront-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudfront/vocabulary/cloudfront-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudfront-vocabulary.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/WhatsNew.html
- group: design
  href: https://artifacts.apis.io/cloudfront/errors/cloudfront-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudfront-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/cloudfront/well-known/cloudfront-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cloudfront-security.txt
- group: other
  href: https://artifacts.apis.io/cloudfront/hosts/cloudfront-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudfront-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloudfront/integrations/cloudfront-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloudfront-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudfront/vendors/cloudfront-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudfront-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: other
  href: https://artifacts.apis.io/cloudfront/vendor-facets/cloudfront-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/cloudfront-vendor-facets.yml
- group: other
  href: https://artifacts.apis.io/cloudfront/overlays/cloudfront-publickeys-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudfront-publickeys-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cloudfront/capabilities/cloudfront-capability-edges.yml
  title: CloudFront Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudfront-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloudfront/agentic-access/cloudfront-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudfront-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudfront/security/cloudfront-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloudfront-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cloudfront/security/cloudfront-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudfront-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudfront/security/cloudfront-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudfront-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudfront/authentication/cloudfront-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudfront-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/cloudfront/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/cloudfront/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/cloudfront/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: Canonical
  url: https://github.com/api-evangelist/amazon-cloudfront
- group: build
  href: https://artifacts.apis.io/cloudfront/packages/cloudfront-packages.yml
  title: ''
  type: Packages
  url: packages/cloudfront-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudfront/packages/cloudfront-packages.yml
  title: First-party AWS SDK clients for CloudFront
  type: SDKs
  url: packages/cloudfront-packages.yml
- group: agent
  href: https://artifacts.apis.io/cloudfront/well-known/cloudfront-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudfront-well-known.yml
- group: auth
  title: ''
  type: SecurityTxt
  url: https://aws.amazon.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/cloudfront/mcp/cloudfront-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudfront-mcp.yml
- group: build
  href: https://artifacts.apis.io/cloudfront/mcp/cloudfront-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cloudfront-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloudfront/llms/cloudfront-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudfront-llms.txt
- group: design
  href: https://artifacts.apis.io/cloudfront/conformance/cloudfront-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudfront-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/programs/
- group: design
  href: https://artifacts.apis.io/cloudfront/errors/cloudfront-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudfront-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cloudfront/lifecycle/cloudfront-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudfront-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudfront/conventions/cloudfront-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudfront-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudfront/conventions/cloudfront-conventions.yml
  title: CallerReference replay protection (partial coverage) + ETag/If-Match concurrency
  type: Idempotency
  url: conventions/cloudfront-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cloudfront/changelog/cloudfront-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudfront-changelog.yml
- group: build
  href: https://artifacts.apis.io/cloudfront/cli/cloudfront-cli.yml
  title: ''
  type: CLI
  url: cli/cloudfront-cli.yml
- group: design
  href: https://artifacts.apis.io/cloudfront/data-model/cloudfront-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudfront-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/cloudfront/plans/cloudfront-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudfront-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudfront/rate-limits/cloudfront-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudfront-rate-limits.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/vulnerability-reporting/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/developer/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cloudfront/latest/APIReference/Welcome.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/GettingStarted.html
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/networking-and-content-delivery/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: SignUp
  url: https://portal.aws.amazon.com/billing/signup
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
  type: SLA
  url: https://aws.amazon.com/cloudfront/sla/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/cloudfront/faqs/
- group: commercial
  href: https://artifacts.apis.io/cloudfront/terms/cloudfront-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudfront-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudfront/compliance/cloudfront-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cloudfront-compliance.yml
created: '2024-01-01'
description: CloudFront is Amazon Web Services' content delivery network (CDN) for delivering data, video, applications, and APIs globally with low latency. This repository is the short-form profile for AWS CloudFront; the canonical AWS service profile lives at amazon-cloudfront in the API Evangelist Network. CloudFront's API is part of the AWS Service Reference and exposes operations for distributions, origins, cache behaviors, invalidations, origin access identities, functions, and Lambda@Edge.
finops:
- has_sources: true
  method: derived
  name: CloudFront Finops
  primary_unit: distribution
  service_category: ''
  slug: cloudfront-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudfront.png
json_schemas:
- name: AssociateDistributionTenantWebACLRequest
  property_count: 3
  slug: cloudfront-associate-distribution-tenant-web-aclrequest
- name: CopyDistributionRequest
  property_count: 5
  slug: cloudfront-copy-distribution-request
- name: CreateAnycastIpListRequest
  property_count: 5
  slug: cloudfront-create-anycast-ip-list-request
- name: CreateAnycastIpListResult
  property_count: 2
  slug: cloudfront-create-anycast-ip-list-result
- name: CreateCachePolicyResult
  property_count: 3
  slug: cloudfront-create-cache-policy-result
- name: CreateCloudFrontOriginAccessIdentityResult
  property_count: 3
  slug: cloudfront-create-cloud-front-origin-access-identity-result
- name: CreateConnectionFunctionRequest
  property_count: 4
  slug: cloudfront-create-connection-function-request
- name: CreateConnectionGroupRequest
  property_count: 5
  slug: cloudfront-create-connection-group-request
- name: CreateContinuousDeploymentPolicyResult
  property_count: 3
  slug: cloudfront-create-continuous-deployment-policy-result
- name: CreateDistributionTenantRequest
  property_count: 9
  slug: cloudfront-create-distribution-tenant-request
- name: CreateFieldLevelEncryptionConfigResult
  property_count: 3
  slug: cloudfront-create-field-level-encryption-config-result
- name: CreateFieldLevelEncryptionProfileResult
  property_count: 3
  slug: cloudfront-create-field-level-encryption-profile-result
- name: CreateFunctionRequest
  property_count: 4
  slug: cloudfront-create-function-request
- name: CreateFunctionResult
  property_count: 3
  slug: cloudfront-create-function-result
- name: CreateInvalidationRequest
  property_count: 2
  slug: cloudfront-create-invalidation-request
- name: CreateInvalidationResult
  property_count: 2
  slug: cloudfront-create-invalidation-result
- name: CreateKeyGroupResult
  property_count: 3
  slug: cloudfront-create-key-group-result
- name: CreateKeyValueStoreRequest
  property_count: 4
  slug: cloudfront-create-key-value-store-request
- name: CreateKeyValueStoreResult
  property_count: 3
  slug: cloudfront-create-key-value-store-result
- name: CreateOriginAccessControlResult
  property_count: 3
  slug: cloudfront-create-origin-access-control-result
- name: CreateOriginRequestPolicyResult
  property_count: 3
  slug: cloudfront-create-origin-request-policy-result
- name: CreatePublicKeyResult
  property_count: 3
  slug: cloudfront-create-public-key-result
- name: CreateRealtimeLogConfigRequest
  property_count: 4
  slug: cloudfront-create-realtime-log-config-request
- name: CreateStreamingDistributionResult
  property_count: 3
  slug: cloudfront-create-streaming-distribution-result
- name: CreateStreamingDistributionWithTagsResult
  property_count: 3
  slug: cloudfront-create-streaming-distribution-with-tags-result
- name: CreateTrustStoreRequest
  property_count: 4
  slug: cloudfront-create-trust-store-request
- name: CreateTrustStoreResult
  property_count: 2
  slug: cloudfront-create-trust-store-result
- name: CreateVpcOriginRequest
  property_count: 2
  slug: cloudfront-create-vpc-origin-request
- name: CreateVpcOriginResult
  property_count: 3
  slug: cloudfront-create-vpc-origin-result
- name: DeleteAnycastIpListRequest
  property_count: 2
  slug: cloudfront-delete-anycast-ip-list-request
- name: DeleteCachePolicyRequest
  property_count: 2
  slug: cloudfront-delete-cache-policy-request
- name: DeleteCloudFrontOriginAccessIdentityRequest
  property_count: 2
  slug: cloudfront-delete-cloud-front-origin-access-identity-request
- name: DeleteConnectionGroupRequest
  property_count: 2
  slug: cloudfront-delete-connection-group-request
- name: DeleteContinuousDeploymentPolicyRequest
  property_count: 2
  slug: cloudfront-delete-continuous-deployment-policy-request
- name: DeleteFieldLevelEncryptionConfigRequest
  property_count: 2
  slug: cloudfront-delete-field-level-encryption-config-request
- name: DeleteFieldLevelEncryptionProfileRequest
  property_count: 2
  slug: cloudfront-delete-field-level-encryption-profile-request
- name: DeleteKeyGroupRequest
  property_count: 2
  slug: cloudfront-delete-key-group-request
- name: DeleteKeyResponse
  property_count: 3
  slug: cloudfront-delete-key-response
- name: DeleteKeyValueStoreRequest
  property_count: 2
  slug: cloudfront-delete-key-value-store-request
- name: DeleteOriginAccessControlRequest
  property_count: 2
  slug: cloudfront-delete-origin-access-control-request
- name: DeleteOriginRequestPolicyRequest
  property_count: 2
  slug: cloudfront-delete-origin-request-policy-request
- name: DeletePublicKeyRequest
  property_count: 2
  slug: cloudfront-delete-public-key-request
- name: DeleteRealtimeLogConfigRequest
  property_count: 2
  slug: cloudfront-delete-realtime-log-config-request
- name: DeleteResourcePolicyRequest
  property_count: 1
  slug: cloudfront-delete-resource-policy-request
- name: DeleteStreamingDistributionRequest
  property_count: 2
  slug: cloudfront-delete-streaming-distribution-request
- name: DeleteTrustStoreRequest
  property_count: 2
  slug: cloudfront-delete-trust-store-request
- name: DeleteVpcOriginRequest
  property_count: 2
  slug: cloudfront-delete-vpc-origin-request
- name: DeleteVpcOriginResult
  property_count: 2
  slug: cloudfront-delete-vpc-origin-result
- name: DescribeKeyValueStoreResponse
  property_count: 8
  slug: cloudfront-describe-key-value-store-response
- name: GetAnycastIpListResult
  property_count: 2
  slug: cloudfront-get-anycast-ip-list-result
- name: GetCachePolicyConfigRequest
  property_count: 1
  slug: cloudfront-get-cache-policy-config-request
- name: GetCachePolicyRequest
  property_count: 1
  slug: cloudfront-get-cache-policy-request
- name: GetCachePolicyResult
  property_count: 2
  slug: cloudfront-get-cache-policy-result
- name: GetCloudFrontOriginAccessIdentityConfigResult
  property_count: 2
  slug: cloudfront-get-cloud-front-origin-access-identity-config-result
- name: GetCloudFrontOriginAccessIdentityResult
  property_count: 2
  slug: cloudfront-get-cloud-front-origin-access-identity-result
- name: GetConnectionFunctionResult
  property_count: 3
  slug: cloudfront-get-connection-function-result
- name: GetConnectionGroupByRoutingEndpointRequest
  property_count: 1
  slug: cloudfront-get-connection-group-by-routing-endpoint-request
- name: GetFieldLevelEncryptionConfigResult
  property_count: 2
  slug: cloudfront-get-field-level-encryption-config-result
- name: GetFieldLevelEncryptionProfileConfigResult
  property_count: 2
  slug: cloudfront-get-field-level-encryption-profile-config-result
- name: GetFieldLevelEncryptionProfileResult
  property_count: 2
  slug: cloudfront-get-field-level-encryption-profile-result
- name: GetFunctionResult
  property_count: 3
  slug: cloudfront-get-function-result
- name: GetInvalidationForDistributionTenantRequest
  property_count: 2
  slug: cloudfront-get-invalidation-for-distribution-tenant-request
- name: GetInvalidationRequest
  property_count: 2
  slug: cloudfront-get-invalidation-request
- name: GetKeyGroupConfigRequest
  property_count: 1
  slug: cloudfront-get-key-group-config-request
- name: GetKeyGroupConfigResult
  property_count: 2
  slug: cloudfront-get-key-group-config-result
- name: GetManagedCertificateDetailsRequest
  property_count: 1
  slug: cloudfront-get-managed-certificate-details-request
- name: GetManagedCertificateDetailsResult
  property_count: 1
  slug: cloudfront-get-managed-certificate-details-result
- name: GetOriginAccessControlConfigResult
  property_count: 2
  slug: cloudfront-get-origin-access-control-config-result
- name: GetOriginAccessControlResult
  property_count: 2
  slug: cloudfront-get-origin-access-control-result
- name: GetOriginRequestPolicyConfigRequest
  property_count: 1
  slug: cloudfront-get-origin-request-policy-config-request
- name: GetOriginRequestPolicyRequest
  property_count: 1
  slug: cloudfront-get-origin-request-policy-request
- name: GetPublicKeyConfigResult
  property_count: 2
  slug: cloudfront-get-public-key-config-result
- name: GetRealtimeLogConfigRequest
  property_count: 2
  slug: cloudfront-get-realtime-log-config-request
- name: GetResourcePolicyRequest
  property_count: 1
  slug: cloudfront-get-resource-policy-request
- name: GetResourcePolicyResult
  property_count: 2
  slug: cloudfront-get-resource-policy-result
- name: GetStreamingDistributionResult
  property_count: 2
  slug: cloudfront-get-streaming-distribution-result
- name: ListAnycastIpListsRequest
  property_count: 2
  slug: cloudfront-list-anycast-ip-lists-request
- name: ListCachePoliciesRequest
  property_count: 3
  slug: cloudfront-list-cache-policies-request
- name: ListCloudFrontOriginAccessIdentitiesRequest
  property_count: 2
  slug: cloudfront-list-cloud-front-origin-access-identities-request
- name: ListConflictingAliasesRequest
  property_count: 4
  slug: cloudfront-list-conflicting-aliases-request
- name: ListConflictingAliasesResult
  property_count: 1
  slug: cloudfront-list-conflicting-aliases-result
- name: ListConnectionFunctionsRequest
  property_count: 3
  slug: cloudfront-list-connection-functions-request
- name: ListConnectionFunctionsResult
  property_count: 2
  slug: cloudfront-list-connection-functions-result
- name: ListConnectionGroupsRequest
  property_count: 3
  slug: cloudfront-list-connection-groups-request
- name: ListConnectionGroupsResult
  property_count: 2
  slug: cloudfront-list-connection-groups-result
- name: ListContinuousDeploymentPoliciesRequest
  property_count: 2
  slug: cloudfront-list-continuous-deployment-policies-request
- name: ListDistributionTenantsByCustomizationRequest
  property_count: 4
  slug: cloudfront-list-distribution-tenants-by-customization-request
- name: ListDistributionTenantsByCustomizationResult
  property_count: 2
  slug: cloudfront-list-distribution-tenants-by-customization-result
- name: ListDistributionsByOriginRequestPolicyIdRequest
  property_count: 3
  slug: cloudfront-list-distributions-by-origin-request-policy-id-request
- name: ListDistributionsByRealtimeLogConfigRequest
  property_count: 4
  slug: cloudfront-list-distributions-by-realtime-log-config-request
- name: ListDistributionsByResponseHeadersPolicyIdRequest
  property_count: 3
  slug: cloudfront-list-distributions-by-response-headers-policy-id-request
- name: ListDistributionsByWebACLIdRequest
  property_count: 3
  slug: cloudfront-list-distributions-by-web-aclid-request
- name: ListDomainConflictsRequest
  property_count: 4
  slug: cloudfront-list-domain-conflicts-request
- name: ListDomainConflictsResult
  property_count: 2
  slug: cloudfront-list-domain-conflicts-result
- name: ListFieldLevelEncryptionConfigsRequest
  property_count: 2
  slug: cloudfront-list-field-level-encryption-configs-request
- name: ListFieldLevelEncryptionProfilesRequest
  property_count: 2
  slug: cloudfront-list-field-level-encryption-profiles-request
- name: ListFunctionsRequest
  property_count: 3
  slug: cloudfront-list-functions-request
- name: ListInvalidationsForDistributionTenantRequest
  property_count: 3
  slug: cloudfront-list-invalidations-for-distribution-tenant-request
- name: ListInvalidationsRequest
  property_count: 3
  slug: cloudfront-list-invalidations-request
- name: ListKeyGroupsRequest
  property_count: 2
  slug: cloudfront-list-key-groups-request
- name: ListKeyValueStoresRequest
  property_count: 3
  slug: cloudfront-list-key-value-stores-request
- name: ListKeysRequest
  property_count: 3
  slug: cloudfront-list-keys-request
- name: ListOriginAccessControlsRequest
  property_count: 2
  slug: cloudfront-list-origin-access-controls-request
- name: ListOriginRequestPoliciesRequest
  property_count: 3
  slug: cloudfront-list-origin-request-policies-request
- name: ListPublicKeysRequest
  property_count: 2
  slug: cloudfront-list-public-keys-request
- name: ListRealtimeLogConfigsRequest
  property_count: 2
  slug: cloudfront-list-realtime-log-configs-request
- name: ListRealtimeLogConfigsResult
  property_count: 1
  slug: cloudfront-list-realtime-log-configs-result
- name: ListResponseHeadersPoliciesRequest
  property_count: 3
  slug: cloudfront-list-response-headers-policies-request
- name: ListStreamingDistributionsRequest
  property_count: 2
  slug: cloudfront-list-streaming-distributions-request
- name: ListTagsForResourceRequest
  property_count: 1
  slug: cloudfront-list-tags-for-resource-request
- name: ListTagsForResourceResult
  property_count: 1
  slug: cloudfront-list-tags-for-resource-result
- name: ListTrustStoresRequest
  property_count: 2
  slug: cloudfront-list-trust-stores-request
- name: ListTrustStoresResult
  property_count: 2
  slug: cloudfront-list-trust-stores-result
- name: ListVpcOriginsRequest
  property_count: 2
  slug: cloudfront-list-vpc-origins-request
- name: PutKeyRequest
  property_count: 4
  slug: cloudfront-put-key-request
- name: PutKeyResponse
  property_count: 3
  slug: cloudfront-put-key-response
- name: PutResourcePolicyRequest
  property_count: 2
  slug: cloudfront-put-resource-policy-request
- name: PutResourcePolicyResult
  property_count: 1
  slug: cloudfront-put-resource-policy-result
- name: TagResourceRequest
  property_count: 2
  slug: cloudfront-tag-resource-request
- name: TestConnectionFunctionRequest
  property_count: 4
  slug: cloudfront-test-connection-function-request
- name: TestFunctionRequest
  property_count: 4
  slug: cloudfront-test-function-request
- name: UntagResourceRequest
  property_count: 2
  slug: cloudfront-untag-resource-request
- name: UpdateAnycastIpListRequest
  property_count: 4
  slug: cloudfront-update-anycast-ip-list-request
- name: UpdateCachePolicyRequest
  property_count: 3
  slug: cloudfront-update-cache-policy-request
- name: UpdateCloudFrontOriginAccessIdentityRequest
  property_count: 3
  slug: cloudfront-update-cloud-front-origin-access-identity-request
- name: UpdateConnectionFunctionRequest
  property_count: 4
  slug: cloudfront-update-connection-function-request
- name: UpdateConnectionGroupRequest
  property_count: 5
  slug: cloudfront-update-connection-group-request
- name: UpdateContinuousDeploymentPolicyRequest
  property_count: 3
  slug: cloudfront-update-continuous-deployment-policy-request
- name: UpdateDistributionTenantRequest
  property_count: 9
  slug: cloudfront-update-distribution-tenant-request
- name: UpdateDomainAssociationRequest
  property_count: 3
  slug: cloudfront-update-domain-association-request
- name: UpdateDomainAssociationResult
  property_count: 3
  slug: cloudfront-update-domain-association-result
- name: UpdateFieldLevelEncryptionConfigRequest
  property_count: 3
  slug: cloudfront-update-field-level-encryption-config-request
- name: UpdateFieldLevelEncryptionConfigResult
  property_count: 2
  slug: cloudfront-update-field-level-encryption-config-result
- name: UpdateFieldLevelEncryptionProfileRequest
  property_count: 3
  slug: cloudfront-update-field-level-encryption-profile-request
- name: UpdateFunctionRequest
  property_count: 4
  slug: cloudfront-update-function-request
- name: UpdateKeyGroupRequest
  property_count: 3
  slug: cloudfront-update-key-group-request
- name: UpdateKeyValueStoreRequest
  property_count: 3
  slug: cloudfront-update-key-value-store-request
- name: UpdateKeysRequest
  property_count: 4
  slug: cloudfront-update-keys-request
- name: UpdateKeysResponse
  property_count: 3
  slug: cloudfront-update-keys-response
- name: UpdateOriginAccessControlRequest
  property_count: 3
  slug: cloudfront-update-origin-access-control-request
- name: UpdateOriginRequestPolicyRequest
  property_count: 3
  slug: cloudfront-update-origin-request-policy-request
- name: UpdatePublicKeyRequest
  property_count: 3
  slug: cloudfront-update-public-key-request
- name: UpdatePublicKeyResult
  property_count: 2
  slug: cloudfront-update-public-key-result
- name: UpdateRealtimeLogConfigRequest
  property_count: 5
  slug: cloudfront-update-realtime-log-config-request
- name: UpdateStreamingDistributionRequest
  property_count: 3
  slug: cloudfront-update-streaming-distribution-request
- name: UpdateTrustStoreRequest
  property_count: 4
  slug: cloudfront-update-trust-store-request
- name: UpdateVpcOriginRequest
  property_count: 3
  slug: cloudfront-update-vpc-origin-request
- name: VerifyDnsConfigurationRequest
  property_count: 2
  slug: cloudfront-verify-dns-configuration-request
- name: VerifyDnsConfigurationResult
  property_count: 1
  slug: cloudfront-verify-dns-configuration-result
jsonld:
- class_count: 120
  name: Cloudfront Context
  property_count: 82
  slug: cloudfront-context
layout: provider
mcp_servers:
- description: Remote MCP server at aws-mcp.us-east-1.api.aws requiring an API key; 8 tools listed.
  name: CloudFront MCP Server
  slug: cloudfront-mcp-yml
modified: '2026-09-16'
name: CloudFront
nav: Providers
network: true
overview: 'CloudFront is listed with 34 APIs on the [APIs.io](https://apis.io/) network, including CachePolicies API, Distributions API, Functions API, and 31 more. Tagged areas include Amazon Web Services, CDN, Caching, Content Delivery, and Edge Computing.


  The CloudFront catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CloudFront''s developer surface includes sandbox, authentication, documentation, pricing, changelog, CLI, API reference, and 51 more developer resources.'
plans:
- name: CloudFront Plans Pricing
  plan_count: 5
  slug: cloudfront-plans-pricing
- name: CloudFront Price Estimates
  plan_count: 0
  slug: cloudfront-price-estimates
random_paper: 8
rate_limits:
- limit_count: 12
  name: CloudFront Rate Limits
  slug: cloudfront-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: CloudFront API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 5
  slug: cloudfront-rules
score:
  band: exemplar
  composite: 82.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 79.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 81.98
  coverage:
    artifact_dirs: 44
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 85.2
    developer_ergonomics: 80.8
    discoverability: 91.7
    operational_transparency: 83.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 82.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 33
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudfront/cloudfront-2026-06-20T174603.png
security:
- kind: authentication
  name: CloudFront Authentication
  slug: cloudfront-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CloudFront Domain Security
  slug: cloudfront-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CloudFront Vulnerability Disclosure
  slug: cloudfront-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CloudFront Trust Center
  slug: cloudfront-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 3
skills:
- name: invalidate-cached-cloudfront-content
  slug: cloudfront-invalidate-cached-content
  url: https://artifacts.apis.io/cloudfront/skills/cloudfront-invalidate-cached-content.md
- name: lock-a-cloudfront-origin-down-with-origin-access-control
  slug: cloudfront-lock-origin-with-oac
  url: https://artifacts.apis.io/cloudfront/skills/cloudfront-lock-origin-with-oac.md
- name: update-a-cloudfront-distribution-safely
  slug: cloudfront-update-distribution-safely
  url: https://artifacts.apis.io/cloudfront/skills/cloudfront-update-distribution-safely.md
slug: cloudfront
tags:
- Amazon Web Services
- CDN
- Caching
- Content Delivery
- Edge Computing
- Lambda@Edge
- Networks
website: https://aws.amazon.com/cloudfront/
---
