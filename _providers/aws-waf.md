---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: AWS WAF Agentic Access
  operation_count: 77
  slug: aws-waf-agentic-access
  summary_line: 77 operations · 53 acting
api_count: 18
apis:
- description: 'REST API for creating and managing web ACLs, rule groups, IP sets, regex pattern sets, and logging configurations across regional and CloudFront-scoped AWS WAF deployments. Requests are authenticated '
  name: AWS WAFV2 API
  slug: wafv2-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The AWS WAFV2 API API from AWS WAF — 1 operation(s) for aws wafv2 api.
  name: AWS WAF AWS WAFV2 API
  phrasing_intents:
  - id: GetSampledRequests
    intent: Sample requests a web ACL received
    question: How do I get a sample of requests that hit my web ACL?
  - id: TagResource
    intent: Tag a WAF resource
    question: How do I tag a web ACL or IP set for billing?
  - id: UntagResource
    intent: Remove tags from a WAF resource
    question: How do I remove tags from a web ACL?
  - id: ListTagsForResource
    intent: List tags on a WAF resource
    question: Which tags are on my web ACL?
  - id: CreateWebACLMigrationStack
    intent: Create a CloudFormation stack for a classic web ACL
    question: How do I migrate a classic web ACL to WAF v2 with a CloudFormation stack?
  - id: GetChangeToken
    intent: Get a WAF Classic change token
    question: How do I get a change token before creating or updating a WAF Classic object?
  - id: GetChangeTokenStatus
    intent: Check a WAF Classic change token status
    question: Is my WAF Classic change token still pending?
  - id: GetRateBasedRuleManagedKeys
    intent: List IPs blocked by a rate-based rule
    question: Which IP addresses are currently blocked by my rate-based rule?
  phrasing_ops: 10
  slug: aws-waf-aws-wafv2-api-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The IP Sets API from AWS WAF — 1 operation(s) for ip sets.
  name: AWS WAF IP Sets API
  phrasing_intents:
  - id: CreateIPSet
    intent: Create an IP set
    question: How do I block a range of IP addresses in WAF?
  - id: DeleteIPSet
    intent: Delete an IP set
    question: How do I remove an IP set I no longer use?
  - id: GetIPSet
    intent: Get an IP set
    question: What addresses are in a particular IP set?
  - id: ListIPSets
    intent: List IP sets
    question: Which IP sets do I manage?
  - id: UpdateIPSet
    intent: Update an IP set
    question: How do I add or remove IP addresses in an existing IP set?
  phrasing_ops: 5
  slug: aws-waf-ip-sets-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Rule Groups API from AWS WAF — 1 operation(s) for rule groups.
  name: AWS WAF Rule Groups API
  phrasing_intents:
  - id: CreateRuleGroup
    intent: Create a managed rule group
    question: How do I create a managed rule group for a CloudFront web ACL?
  - id: DeleteRuleGroup
    intent: Delete a managed rule group
    question: How do I delete a managed rule group I no longer use?
  - id: GetRuleGroup
    intent: Get a managed rule group
    question: What rules and capacity does a managed rule group have?
  - id: ListRuleGroups
    intent: List managed rule groups
    question: Which managed rule groups do I own?
  - id: UpdateRuleGroup
    intent: Replace a managed rule group's rules
    question: How do I replace the rules in a managed rule group?
  phrasing_ops: 5
  slug: aws-waf-rule-groups-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Web ACLs API from AWS WAF — 3 operation(s) for web acls.
  name: AWS WAF Web ACLs API
  phrasing_intents:
  - id: AssociateWebACL
    intent: Associate a web ACL with a resource
    question: How do I protect an Application Load Balancer with a web ACL?
  - id: CreateWebACL
    intent: Create a web ACL
    question: How do I create a web ACL that blocks requests that match a SQL injection pattern?
  - id: DeleteWebACL
    intent: Delete a web ACL
    question: How do I delete a web ACL that Firewall Manager manages?
  - id: DisassociateWebACL
    intent: Disassociate a web ACL from a resource
    question: How do I stop protecting an Application Load Balancer with a web ACL?
  - id: GetWebACL
    intent: Get a web ACL
    question: What rules and default action does a particular web ACL have?
  - id: GetWebACLForResource
    intent: Get the web ACL protecting a resource
    question: Which web ACL is protecting a given Application Load Balancer?
  - id: ListWebACLs
    intent: List web ACLs
    question: Which web ACLs do I manage in a given scope?
  - id: UpdateWebACL
    intent: Update a web ACL
    question: How do I change the rules on a web ACL I already created?
  phrasing_ops: 8
  slug: aws-waf-web-acls-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Byte Match Set API from AWS WAF — 5 operation(s) for waf byte match set.
  name: AWS WAF Waf Byte Match Set API
  phrasing_intents:
  - id: CreateByteMatchSet
    intent: Create a byte match set
    question: How do I create a set of byte match filters for a rule?
  - id: DeleteByteMatchSet
    intent: Delete a byte match set
    question: How do I permanently delete a byte match set?
  - id: GetByteMatchSet
    intent: Get a byte match set
    question: What filters does a byte match set contain?
  - id: ListByteMatchSets
    intent: List byte match sets
    question: Which byte match sets have I created?
  - id: UpdateByteMatchSet
    intent: Add or remove byte match filters
    question: How do I add a string to match in the User-Agent header?
  phrasing_ops: 5
  slug: aws-waf-byte-match-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Geo Match Set API from AWS WAF — 5 operation(s) for waf geo match set.
  name: AWS WAF Waf Geo Match Set API
  phrasing_intents:
  - id: CreateGeoMatchSet
    intent: Create a geo match set
    question: How do I block requests from certain countries in AWS WAF Classic?
  - id: DeleteGeoMatchSet
    intent: Delete a geo match set
    question: How do I permanently remove a geo match set I no longer use?
  - id: GetGeoMatchSet
    intent: Get a geo match set
    question: Which countries are in a particular geo match set?
  - id: ListGeoMatchSets
    intent: List geo match sets
    question: What geo match sets do I have?
  - id: UpdateGeoMatchSet
    intent: Add or remove countries from a geo match set
    question: How do I add a country to an existing geo match set?
  phrasing_ops: 5
  slug: aws-waf-geo-match-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Logging Configuration API from AWS WAF — 4 operation(s) for waf logging configuration.
  name: AWS WAF Waf Logging Configuration API
  phrasing_intents:
  - id: DeleteLoggingConfiguration
    intent: Delete a web ACL's logging configuration
    question: How do I stop logging for a web ACL by removing its logging configuration?
  - id: GetLoggingConfiguration
    intent: Get a web ACL's logging configuration
    question: Which log destination is a web ACL currently sending logs to?
  - id: ListLoggingConfigurations
    intent: List logging configurations
    question: Which web ACLs have logging enabled in my account?
  - id: PutLoggingConfiguration
    intent: Enable logging for a web ACL
    question: How do I start logging for a web ACL by creating a logging configuration?
  phrasing_ops: 4
  slug: aws-waf-logging-configuration-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Permission Policy API from AWS WAF — 3 operation(s) for waf permission policy.
  name: AWS WAF Waf Permission Policy API
  phrasing_intents:
  - id: DeletePermissionPolicy
    intent: Remove a shared rule group's IAM policy
    question: How do I stop sharing a rule group with another account by removing its permission policy?
  - id: GetPermissionPolicy
    intent: Get a rule group's permission policy
    question: Which accounts are allowed to use a shared rule group, and how is that policy set?
  - id: PutPermissionPolicy
    intent: Share a rule group with another account
    question: How do I share a rule group with another AWS account?
  phrasing_ops: 3
  slug: aws-waf-permission-policy-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Rate Based Rule API from AWS WAF — 5 operation(s) for waf rate based rule.
  name: AWS WAF Waf Rate Based Rule API
  phrasing_intents:
  - id: CreateRateBasedRule
    intent: Create a rate-based rule
    question: How do I block requests from a single IP address that exceed a rate limit?
  - id: DeleteRateBasedRule
    intent: Delete a rate-based rule
    question: How do I permanently remove a rate-based rule?
  - id: GetRateBasedRule
    intent: Get a rate-based rule
    question: What rate limit and predicates does a rate-based rule have?
  - id: ListRateBasedRules
    intent: List rate-based rules
    question: Which rate-based rules exist in my account?
  - id: UpdateRateBasedRule
    intent: Update a rate-based rule
    question: How do I raise the rate limit on an existing rate-based rule?
  phrasing_ops: 5
  slug: aws-waf-rate-based-rule-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Regex Match Set API from AWS WAF — 5 operation(s) for waf regex match set.
  name: AWS WAF Waf Regex Match Set API
  phrasing_intents:
  - id: CreateRegexMatchSet
    intent: Create a regex match set
    question: How do I create a set of regex patterns to match in web requests?
  - id: DeleteRegexMatchSet
    intent: Delete a regex match set
    question: How do I permanently delete a regex match set?
  - id: GetRegexMatchSet
    intent: Get a regex match set
    question: What filters are in a particular regex match set?
  - id: ListRegexMatchSets
    intent: List regex match sets
    question: Which regex match sets have I created?
  - id: UpdateRegexMatchSet
    intent: Add or remove regex filters in a set
    question: How do I add a regex pattern to a regex match set?
  phrasing_ops: 5
  slug: aws-waf-regex-match-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Regex Pattern Set API from AWS WAF — 5 operation(s) for waf regex pattern set.
  name: AWS WAF Waf Regex Pattern Set API
  phrasing_intents:
  - id: CreateRegexPatternSet
    intent: Create a regex pattern set
    question: How do I create a set of regular expressions to match in WAF rules?
  - id: DeleteRegexPatternSet
    intent: Delete a regex pattern set
    question: How do I remove a regex pattern set I no longer use?
  - id: GetRegexPatternSet
    intent: Get a regex pattern set
    question: What regular expressions are in a particular regex pattern set?
  - id: ListRegexPatternSets
    intent: List regex pattern sets
    question: Which regex pattern sets do I manage in a scope?
  - id: UpdateRegexPatternSet
    intent: Replace a regex pattern set's patterns
    question: How do I change the regular expressions in a regex pattern set?
  phrasing_ops: 5
  slug: aws-waf-regex-pattern-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Rule API from AWS WAF — 5 operation(s) for waf rule.
  name: AWS WAF Waf Rule API
  phrasing_intents:
  - id: CreateRule
    intent: Create a WAF Classic rule
    question: How do I create a new WAF Classic rule to block requests?
  - id: DeleteRule
    intent: Delete a WAF Classic rule
    question: How do I permanently delete a WAF Classic rule?
  - id: GetRule
    intent: Get a WAF Classic rule
    question: What predicates are in a particular WAF Classic rule?
  - id: ListRules
    intent: List WAF Classic rules
    question: Which WAF Classic rules have I created?
  - id: UpdateRule
    intent: Update a WAF Classic rule
    question: How do I add or remove predicates from a WAF Classic rule?
  phrasing_ops: 5
  slug: aws-waf-rule-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Size Constraint Set API from AWS WAF — 5 operation(s) for waf size constraint set.
  name: AWS WAF Waf Size Constraint Set API
  phrasing_intents:
  - id: CreateSizeConstraintSet
    intent: Create a size constraint set
    question: How do I create a set of size constraints for a regional WAF rule?
  - id: DeleteSizeConstraintSet
    intent: Delete a size constraint set
    question: How do I permanently remove a size constraint set I no longer use?
  - id: GetSizeConstraintSet
    intent: Get a size constraint set
    question: What filters are in a particular size constraint set?
  - id: ListSizeConstraintSets
    intent: List size constraint sets
    question: Which size constraint sets exist in my region?
  - id: UpdateSizeConstraintSet
    intent: Add or remove size constraints
    question: How do I add a filter that checks the length of a request header?
  phrasing_ops: 5
  slug: aws-waf-size-constraint-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Sql Injection Match Set API from AWS WAF — 5 operation(s) for waf sql injection match set.
  name: AWS WAF Waf Sql Injection Match Set API
  phrasing_intents:
  - id: CreateSqlInjectionMatchSet
    intent: Create a SQL injection match set
    question: How do I block requests that contain SQL injection patterns?
  - id: DeleteSqlInjectionMatchSet
    intent: Delete a SQL injection match set
    question: How do I permanently remove a SQL injection match set?
  - id: GetSqlInjectionMatchSet
    intent: Get a SQL injection match set
    question: What filters are in a SQL injection match set?
  - id: ListSqlInjectionMatchSets
    intent: List SQL injection match sets
    question: Which SQL injection match sets exist?
  - id: UpdateSqlInjectionMatchSet
    intent: Add or remove SQL injection filters
    question: How do I add SQL injection filters to a match set?
  phrasing_ops: 5
  slug: aws-waf-sql-injection-match-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Xss Match Set API from AWS WAF — 5 operation(s) for waf xss match set.
  name: AWS WAF Waf Xss Match Set API
  phrasing_intents:
  - id: CreateXssMatchSet
    intent: Create an XSS match set
    question: How do I block requests that contain cross-site scripting attacks?
  - id: DeleteXssMatchSet
    intent: Delete an XSS match set
    question: How do I permanently remove an XSS match set?
  - id: GetXssMatchSet
    intent: Get an XSS match set
    question: What filters are in an XSS match set?
  - id: ListXssMatchSets
    intent: List XSS match sets
    question: Which XSS match sets do I have?
  - id: UpdateXssMatchSet
    intent: Add or remove filters in an XSS match set
    question: How do I add a filter to an XSS match set?
  phrasing_ops: 5
  slug: aws-waf-xss-match-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Api Key API from AWS WAF — 3 operation(s) for waf api key.
  name: AWS WAF Waf Api Key API
  phrasing_intents:
  - id: CreateAPIKey
    intent: Create an API key for CAPTCHA
    question: How do I get a CAPTCHA API key for my JavaScript client?
  - id: DeleteAPIKey
    intent: Delete an API key
    question: How do I revoke a CAPTCHA API key?
  - id: ListAPIKeys
    intent: List API keys for a scope
    question: Which CAPTCHA API keys have I created for a scope?
  phrasing_ops: 3
  slug: aws-waf-api-key-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Operations API from AWS WAF — 22 operation(s) for waf operations.
  name: AWS WAF Waf Operations API
  phrasing_intents:
  - id: CheckCapacity
    intent: Check web ACL capacity requirements
    question: How many web ACL capacity units will my rules use?
  - id: DeleteFirewallManagerRuleGroups
    intent: Remove managed rule groups from a web ACL
    question: How do I remove all rule groups that Firewall Manager manages from a web ACL?
  - id: DescribeAllManagedProducts
    intent: List managed rule groups and marketplace offerings
    question: Which managed rule groups and marketplace offerings are available?
  - id: DescribeManagedProductsByVendor
    intent: List managed rule groups from one vendor
    question: What managed rule groups does a specific vendor offer?
  - id: DescribeManagedRuleGroup
    intent: Describe a managed rule group
    question: What rules does a managed rule group contain?
  - id: GenerateMobileSdkReleaseUrl
    intent: Generate a download link for a mobile SDK release
    question: Where do I download the mobile SDK for my app?
  - id: GetDecryptedAPIKey
    intent: Get a decrypted CAPTCHA API key
    question: How do I see the token domains defined on my CAPTCHA API key?
  - id: GetManagedRuleSet
    intent: Get a managed rule set
    question: What rules are in a managed rule set I own?
  phrasing_ops: 22
  slug: aws-waf-operations-api
artifact_total: 117
collections:
- collection_type: open
  name: AWS WAFV2 AWS WAFV2 API API
  slug: open-aws-waf-aws-wafv2-api-api
- collection_type: open
  name: AWS WAFV2 API
  slug: open-aws-waf
common:
- group: commercial
  href: https://artifacts.apis.io/aws-waf/finops/aws-waf-finops.yml
  title: ''
  type: FinOps
  url: finops/aws-waf-finops.yml
- group: operate
  href: https://artifacts.apis.io/aws-waf/rate-limits/aws-waf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aws-waf-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/aws-waf/rules/aws-waf-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-waf-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-waf/json-ld/aws-waf-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-waf-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-waf/vocabulary/aws-waf-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-waf-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aws-waf/data-model/aws-waf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aws-waf-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/aws-waf/errors/aws-waf-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-waf-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aws-waf/conformance/aws-waf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aws-waf-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aws-waf/llms/aws-waf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aws-waf-llms.txt
- group: auth
  href: https://artifacts.apis.io/aws-waf/well-known/aws-waf-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-waf-security.txt
- group: agent
  href: https://artifacts.apis.io/aws-waf/well-known/aws-waf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aws-waf-well-known.yml
- group: other
  href: https://artifacts.apis.io/aws-waf/hosts/aws-waf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aws-waf-hosts.yml
- group: other
  href: https://artifacts.apis.io/aws-waf/vendors/aws-waf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aws-waf-vendors.yml
- group: build
  href: https://artifacts.apis.io/aws-waf/packages/aws-waf-packages.yml
  title: ''
  type: Packages
  url: packages/aws-waf-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: commercial
  href: https://artifacts.apis.io/aws-waf/plans/aws-waf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aws-waf-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/aws-waf/capabilities/aws-waf-capability-edges.yml
  title: AWS WAF Business Capability Map
  type: CapabilityMap
  url: capabilities/aws-waf-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aws-waf/agentic-access/aws-waf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aws-waf-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aws-waf/security/aws-waf-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aws-waf-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aws-waf/security/aws-waf-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aws-waf-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aws-waf/security/aws-waf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aws-waf-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aws-waf/authentication/aws-waf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aws-waf-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/waf/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/waf/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/waf/pricing/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/networking-and-content-delivery/feed/
- group: other
  href: https://artifacts.apis.io/aws-waf/compliance/aws-waf-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aws-waf-compliance.yml
created: '2026-05-11'
description: AWS WAF is a web application firewall that monitors and controls HTTP and HTTPS requests forwarded to protected resources such as Amazon CloudFront distributions, API Gateway REST APIs, Application Load Balancers, AWS AppSync GraphQL APIs, Cognito user pools, App Runner services, Amplify applications, and Verified Access instances. It enables rule-based blocking, rate limiting, and managed rule groups to defend against common web exploits. The AWS WAFV2 API and AWS SDKs provide programmatic access using AWS Signature Version 4 authentication.
finops:
- has_sources: true
  method: derived
  name: AWS WAF Finops
  primary_unit: webacl
  service_category: ''
  slug: aws-waf-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aws-waf.png
json_schemas:
- name: AWS WAF Web ACL
  property_count: 10
  slug: amazon-waf-web-acl
- name: CreateAPIKeyRequest
  property_count: 2
  slug: aws-waf-create-apikey-request
- name: CreateAPIKeyResponse
  property_count: 1
  slug: aws-waf-create-apikey-response
- name: CreateByteMatchSetRequest
  property_count: 2
  slug: aws-waf-create-byte-match-set-request
- name: CreateByteMatchSetResponse
  property_count: 2
  slug: aws-waf-create-byte-match-set-response
- name: CreateGeoMatchSetRequest
  property_count: 2
  slug: aws-waf-create-geo-match-set-request
- name: CreateGeoMatchSetResponse
  property_count: 2
  slug: aws-waf-create-geo-match-set-response
- name: CreateRateBasedRuleRequest
  property_count: 6
  slug: aws-waf-create-rate-based-rule-request
- name: CreateRateBasedRuleResponse
  property_count: 2
  slug: aws-waf-create-rate-based-rule-response
- name: CreateRegexMatchSetRequest
  property_count: 2
  slug: aws-waf-create-regex-match-set-request
- name: CreateRegexMatchSetResponse
  property_count: 2
  slug: aws-waf-create-regex-match-set-response
- name: CreateRegexPatternSetRequest
  property_count: 5
  slug: aws-waf-create-regex-pattern-set-request
- name: CreateRuleRequest
  property_count: 4
  slug: aws-waf-create-rule-request
- name: CreateRuleResponse
  property_count: 2
  slug: aws-waf-create-rule-response
- name: CreateSizeConstraintSetRequest
  property_count: 2
  slug: aws-waf-create-size-constraint-set-request
- name: CreateSizeConstraintSetResponse
  property_count: 2
  slug: aws-waf-create-size-constraint-set-response
- name: CreateSqlInjectionMatchSetRequest
  property_count: 2
  slug: aws-waf-create-sql-injection-match-set-request
- name: CreateSqlInjectionMatchSetResponse
  property_count: 2
  slug: aws-waf-create-sql-injection-match-set-response
- name: CreateWebACLMigrationStackRequest
  property_count: 3
  slug: aws-waf-create-web-aclmigration-stack-request
- name: CreateXssMatchSetRequest
  property_count: 2
  slug: aws-waf-create-xss-match-set-request
- name: CreateXssMatchSetResponse
  property_count: 2
  slug: aws-waf-create-xss-match-set-response
- name: DeleteAPIKeyRequest
  property_count: 2
  slug: aws-waf-delete-apikey-request
- name: DeleteAPIKeyResponse
  property_count: 0
  slug: aws-waf-delete-apikey-response
- name: DeleteByteMatchSetRequest
  property_count: 2
  slug: aws-waf-delete-byte-match-set-request
- name: DeleteGeoMatchSetRequest
  property_count: 2
  slug: aws-waf-delete-geo-match-set-request
- name: DeleteLoggingConfigurationRequest
  property_count: 3
  slug: aws-waf-delete-logging-configuration-request
- name: DeletePermissionPolicyRequest
  property_count: 1
  slug: aws-waf-delete-permission-policy-request
- name: DeletePermissionPolicyResponse
  property_count: 0
  slug: aws-waf-delete-permission-policy-response
- name: DeleteRateBasedRuleRequest
  property_count: 2
  slug: aws-waf-delete-rate-based-rule-request
- name: DeleteRegexMatchSetRequest
  property_count: 2
  slug: aws-waf-delete-regex-match-set-request
- name: DeleteRegexPatternSetRequest
  property_count: 4
  slug: aws-waf-delete-regex-pattern-set-request
- name: DeleteRuleRequest
  property_count: 2
  slug: aws-waf-delete-rule-request
- name: DeleteSizeConstraintSetRequest
  property_count: 2
  slug: aws-waf-delete-size-constraint-set-request
- name: DeleteSqlInjectionMatchSetRequest
  property_count: 2
  slug: aws-waf-delete-sql-injection-match-set-request
- name: DeleteXssMatchSetRequest
  property_count: 2
  slug: aws-waf-delete-xss-match-set-request
- name: DescribeManagedRuleGroupResponse
  property_count: 7
  slug: aws-waf-describe-managed-rule-group-response
- name: GetLoggingConfigurationRequest
  property_count: 3
  slug: aws-waf-get-logging-configuration-request
- name: GetLoggingConfigurationResponse
  property_count: 1
  slug: aws-waf-get-logging-configuration-response
- name: GetPermissionPolicyRequest
  property_count: 1
  slug: aws-waf-get-permission-policy-request
- name: GetPermissionPolicyResponse
  property_count: 1
  slug: aws-waf-get-permission-policy-response
- name: GetRegexPatternSetRequest
  property_count: 3
  slug: aws-waf-get-regex-pattern-set-request
- name: GetRegexPatternSetResponse
  property_count: 2
  slug: aws-waf-get-regex-pattern-set-response
- name: GetRevenueStatisticsRequest
  property_count: 10
  slug: aws-waf-get-revenue-statistics-request
- name: GetSampledRequestsRequest
  property_count: 5
  slug: aws-waf-get-sampled-requests-request
- name: GetSampledRequestsResponse
  property_count: 3
  slug: aws-waf-get-sampled-requests-response
- name: GetTopPathStatisticsByTrafficRequest
  property_count: 10
  slug: aws-waf-get-top-path-statistics-by-traffic-request
- name: ListActivatedRulesInRuleGroupRequest
  property_count: 3
  slug: aws-waf-list-activated-rules-in-rule-group-request
- name: ListAPIKeysRequest
  property_count: 3
  slug: aws-waf-list-apikeys-request
- name: ListAPIKeysResponse
  property_count: 3
  slug: aws-waf-list-apikeys-response
- name: ListAvailableManagedRuleGroupVersionsRequest
  property_count: 5
  slug: aws-waf-list-available-managed-rule-group-versions-request
- name: ListByteMatchSetsRequest
  property_count: 2
  slug: aws-waf-list-byte-match-sets-request
- name: ListByteMatchSetsResponse
  property_count: 2
  slug: aws-waf-list-byte-match-sets-response
- name: ListGeoMatchSetsRequest
  property_count: 2
  slug: aws-waf-list-geo-match-sets-request
- name: ListGeoMatchSetsResponse
  property_count: 2
  slug: aws-waf-list-geo-match-sets-response
- name: ListLoggingConfigurationsRequest
  property_count: 4
  slug: aws-waf-list-logging-configurations-request
- name: ListLoggingConfigurationsResponse
  property_count: 2
  slug: aws-waf-list-logging-configurations-response
- name: ListRateBasedRulesRequest
  property_count: 2
  slug: aws-waf-list-rate-based-rules-request
- name: ListRateBasedRulesResponse
  property_count: 2
  slug: aws-waf-list-rate-based-rules-response
- name: ListRegexMatchSetsRequest
  property_count: 2
  slug: aws-waf-list-regex-match-sets-request
- name: ListRegexMatchSetsResponse
  property_count: 2
  slug: aws-waf-list-regex-match-sets-response
- name: ListRegexPatternSetsRequest
  property_count: 3
  slug: aws-waf-list-regex-pattern-sets-request
- name: ListRulesRequest
  property_count: 2
  slug: aws-waf-list-rules-request
- name: ListRulesResponse
  property_count: 2
  slug: aws-waf-list-rules-response
- name: ListSizeConstraintSetsRequest
  property_count: 2
  slug: aws-waf-list-size-constraint-sets-request
- name: ListSizeConstraintSetsResponse
  property_count: 2
  slug: aws-waf-list-size-constraint-sets-response
- name: ListSqlInjectionMatchSetsRequest
  property_count: 2
  slug: aws-waf-list-sql-injection-match-sets-request
- name: ListSqlInjectionMatchSetsResponse
  property_count: 2
  slug: aws-waf-list-sql-injection-match-sets-response
- name: ListSubscribedRuleGroupsRequest
  property_count: 2
  slug: aws-waf-list-subscribed-rule-groups-request
- name: ListTagsForResourceRequest
  property_count: 3
  slug: aws-waf-list-tags-for-resource-request
- name: ListXssMatchSetsRequest
  property_count: 2
  slug: aws-waf-list-xss-match-sets-request
- name: ListXssMatchSetsResponse
  property_count: 2
  slug: aws-waf-list-xss-match-sets-response
- name: PutLoggingConfigurationRequest
  property_count: 1
  slug: aws-waf-put-logging-configuration-request
- name: PutManagedRuleSetVersionsRequest
  property_count: 6
  slug: aws-waf-put-managed-rule-set-versions-request
- name: PutPermissionPolicyRequest
  property_count: 2
  slug: aws-waf-put-permission-policy-request
- name: PutPermissionPolicyResponse
  property_count: 0
  slug: aws-waf-put-permission-policy-response
- name: UpdateByteMatchSetRequest
  property_count: 3
  slug: aws-waf-update-byte-match-set-request
- name: UpdateGeoMatchSetRequest
  property_count: 3
  slug: aws-waf-update-geo-match-set-request
- name: UpdateManagedRuleSetVersionExpiryDateRequest
  property_count: 6
  slug: aws-waf-update-managed-rule-set-version-expiry-date-request
- name: UpdateRateBasedRuleRequest
  property_count: 4
  slug: aws-waf-update-rate-based-rule-request
- name: UpdateRegexMatchSetRequest
  property_count: 3
  slug: aws-waf-update-regex-match-set-request
- name: UpdateRegexPatternSetRequest
  property_count: 6
  slug: aws-waf-update-regex-pattern-set-request
- name: UpdateRuleRequest
  property_count: 3
  slug: aws-waf-update-rule-request
- name: UpdateSizeConstraintSetRequest
  property_count: 3
  slug: aws-waf-update-size-constraint-set-request
- name: UpdateSqlInjectionMatchSetRequest
  property_count: 3
  slug: aws-waf-update-sql-injection-match-set-request
- name: UpdateXssMatchSetRequest
  property_count: 3
  slug: aws-waf-update-xss-match-set-request
jsonld:
- class_count: 7
  name: Amazon Waf Context
  property_count: 5
  slug: amazon-waf-context
- class_count: 120
  name: Aws Waf Context
  property_count: 147
  slug: aws-waf-context
layout: provider
modified: '2026-09-16'
name: AWS WAF
nav: Providers
network: true
overview: 'AWS WAF is listed with 18 APIs on the [APIs.io](https://apis.io/) network, including AWS WAFV2 API, IP Sets API, Rule Groups API, and 15 more. Tagged areas include Security, Web Application Firewall, DDoS Protection, Bot Management, and Edge Security.


  The AWS WAF catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  AWS WAF''s developer surface includes support, signup flow, sandbox, getting-started guide, authentication, documentation, pricing, and 31 more developer resources.'
plans:
- name: AWS WAF Plans Pricing
  plan_count: 6
  slug: aws-waf-plans-pricing
- name: AWS WAF Price Estimates
  plan_count: 0
  slug: aws-waf-price-estimates
random_paper: 14
rate_limits:
- limit_count: 1
  name: AWS WAF Rate Limits
  slug: aws-waf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: AWS WAF API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: aws-waf-rules
score:
  band: exemplar
  composite: 72.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 69.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.85
  coverage:
    artifact_dirs: 37
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 69.8
    discoverability: 91.1
    operational_transparency: 52.4
  previous_composite: 72.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 17
    mcp: derived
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
    score: 11.1
screenshot: https://apis.io/screenshots/aws-waf/aws-waf-2026-06-20T172801.png
security:
- kind: authentication
  name: AWS WAF Authentication
  slug: aws-waf-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AWS WAF Domain Security
  slug: aws-waf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AWS WAF Vulnerability Disclosure
  slug: aws-waf-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AWS WAF Trust Center
  slug: aws-waf-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: aws-waf
tags:
- Security
- Web Application Firewall
- DDoS Protection
- Bot Management
- Edge Security
- Cloud
- Amazon Web Services
website: https://aws.amazon.com/waf/
---
