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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-12'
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
  slug: aws-waf-aws-wafv2-api-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The IP Sets API from AWS WAF — 1 operation(s) for ip sets.
  name: AWS WAF IP Sets API
  slug: aws-waf-ip-sets-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Rule Groups API from AWS WAF — 1 operation(s) for rule groups.
  name: AWS WAF Rule Groups API
  slug: aws-waf-rule-groups-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Web ACLs API from AWS WAF — 3 operation(s) for web acls.
  name: AWS WAF Web ACLs API
  slug: aws-waf-web-acls-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Byte Match Set API from AWS WAF — 5 operation(s) for waf byte match set.
  name: AWS WAF Waf Byte Match Set API
  slug: aws-waf-byte-match-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Geo Match Set API from AWS WAF — 5 operation(s) for waf geo match set.
  name: AWS WAF Waf Geo Match Set API
  slug: aws-waf-geo-match-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Logging Configuration API from AWS WAF — 4 operation(s) for waf logging configuration.
  name: AWS WAF Waf Logging Configuration API
  slug: aws-waf-logging-configuration-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Permission Policy API from AWS WAF — 3 operation(s) for waf permission policy.
  name: AWS WAF Waf Permission Policy API
  slug: aws-waf-permission-policy-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Rate Based Rule API from AWS WAF — 5 operation(s) for waf rate based rule.
  name: AWS WAF Waf Rate Based Rule API
  slug: aws-waf-rate-based-rule-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Regex Match Set API from AWS WAF — 5 operation(s) for waf regex match set.
  name: AWS WAF Waf Regex Match Set API
  slug: aws-waf-regex-match-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Regex Pattern Set API from AWS WAF — 5 operation(s) for waf regex pattern set.
  name: AWS WAF Waf Regex Pattern Set API
  slug: aws-waf-regex-pattern-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Rule API from AWS WAF — 5 operation(s) for waf rule.
  name: AWS WAF Waf Rule API
  slug: aws-waf-rule-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Size Constraint Set API from AWS WAF — 5 operation(s) for waf size constraint set.
  name: AWS WAF Waf Size Constraint Set API
  slug: aws-waf-size-constraint-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Sql Injection Match Set API from AWS WAF — 5 operation(s) for waf sql injection match set.
  name: AWS WAF Waf Sql Injection Match Set API
  slug: aws-waf-sql-injection-match-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Xss Match Set API from AWS WAF — 5 operation(s) for waf xss match set.
  name: AWS WAF Waf Xss Match Set API
  slug: aws-waf-xss-match-set-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Api Key API from AWS WAF — 3 operation(s) for waf api key.
  name: AWS WAF Waf Api Key API
  slug: aws-waf-api-key-api
- baseURL: https://wafv2.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Waf Operations API from AWS WAF — 22 operation(s) for waf operations.
  name: AWS WAF Waf Operations API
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
  title: ''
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
random_paper: 22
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
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 69.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.8
  coverage:
    artifact_dirs: 36
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 79.3
    developer_ergonomics: 69.8
    discoverability: 91.1
    operational_transparency: 52.4
  previous_composite: 72.9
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
    score: 35.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
