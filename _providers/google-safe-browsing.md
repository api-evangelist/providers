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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Google Safe Browsing Agentic Access
  operation_count: 13
  slug: google-safe-browsing-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 8
apis:
- baseURL: https://safebrowsing.googleapis.com
  baseurl_source: declared
  description: The Hashes API from Google Safe Browsing — 2 operation(s) for hashes.
  name: Google Safe Browsing Hashes API
  slug: google-safe-browsing-hashes-api
- baseURL: https://safebrowsing.googleapis.com
  baseurl_source: declared
  description: The HashList API from Google Safe Browsing — 1 operation(s) for hashlist.
  name: Google Safe Browsing Hash List API
  slug: google-safe-browsing-hashlist-api
- baseURL: https://safebrowsing.googleapis.com
  baseurl_source: declared
  description: The HashLists API from Google Safe Browsing — 2 operation(s) for hashlists.
  name: Google Safe Browsing Hash Lists API
  slug: google-safe-browsing-hashlists-api
- baseURL: https://webrisk.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Safe Browsing — 4 operation(s) for projects.
  name: Google Safe Browsing Projects API
  slug: google-safe-browsing-projects-api
- baseURL: https://webrisk.googleapis.com
  baseurl_source: declared
  description: The ThreatLists API from Google Safe Browsing — 1 operation(s) for threatlists.
  name: Google Safe Browsing Threat Lists API
  slug: google-safe-browsing-threatlists-api
- baseURL: https://webrisk.googleapis.com
  baseurl_source: declared
  description: The Uris API from Google Safe Browsing — 1 operation(s) for uris.
  name: Google Safe Browsing Uris API
  slug: google-safe-browsing-uris-api
- baseURL: https://safebrowsing.googleapis.com
  baseurl_source: declared
  description: The Urls API from Google Safe Browsing — 1 operation(s) for urls.
  name: Google Safe Browsing URLs API
  slug: google-safe-browsing-urls-api
artifact_total: 42
collections:
- collection_type: postman
  name: Google Safe Browsing fullHashes:find API
  slug: postman-google-safe-browsing-fullhashes-find-api
- collection_type: postman
  name: Google Safe Browsing fullHashes:find threatLists API
  slug: postman-google-safe-browsing-threatlists-api
- collection_type: postman
  name: Google Safe Browsing fullHashes:find threatListUpdates:fetch API
  slug: postman-google-safe-browsing-threatlistupdates-fetch-api
- collection_type: postman
  name: Google Safe Browsing fullHashes:find threatMatches:find API
  slug: postman-google-safe-browsing-threatmatches-find-api
- collection_type: open
  name: Google Safe Browsing fullHashes:find API
  slug: open-google-safe-browsing-fullhashes-find-api
- collection_type: open
  name: Google Safe Browsing fullHashes:find threatLists API
  slug: open-google-safe-browsing-threatlists-api
- collection_type: open
  name: Google Safe Browsing fullHashes:find threatListUpdates:fetch API
  slug: open-google-safe-browsing-threatlistupdates-fetch-api
- collection_type: open
  name: Google Safe Browsing fullHashes:find threatMatches:find API
  slug: open-google-safe-browsing-threatmatches-find-api
- collection_type: open
  name: Google Safe Browsing API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-safe-browsing/rules/google-safe-browsing-rules.yml
  title: ''
  type: Spectral
  url: rules/google-safe-browsing-rules.yml
- group: design
  href: https://artifacts.apis.io/google-safe-browsing/rules/google-safe-browsing-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-safe-browsing-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-safe-browsing/json-ld/google-safe-browsing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-safe-browsing-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-safe-browsing/vocabulary/google-safe-browsing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-safe-browsing-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-safe-browsing/data-model/google-safe-browsing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-safe-browsing-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-safe-browsing/conventions/google-safe-browsing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-safe-browsing-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-safe-browsing/lifecycle/google-safe-browsing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-safe-browsing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-safe-browsing/errors/google-safe-browsing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-safe-browsing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-safe-browsing/conformance/google-safe-browsing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-safe-browsing-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-safe-browsing/llms/google-safe-browsing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-safe-browsing-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-safe-browsing/well-known/google-safe-browsing-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-safe-browsing-security.txt
- group: agent
  href: https://artifacts.apis.io/google-safe-browsing/well-known/google-safe-browsing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-safe-browsing-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-safe-browsing/hosts/google-safe-browsing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-safe-browsing-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-safe-browsing/packages/google-safe-browsing-packages.yml
  title: ''
  type: SDKs
  url: packages/google-safe-browsing-packages.yml
- group: build
  href: https://artifacts.apis.io/google-safe-browsing/packages/google-safe-browsing-packages.yml
  title: ''
  type: Packages
  url: packages/google-safe-browsing-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S86639944:1794453674501095
- group: auth
  href: https://artifacts.apis.io/google-safe-browsing/scopes/google-safe-browsing-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-safe-browsing-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/google-safe-browsing/plans/google-safe-browsing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-safe-browsing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-safe-browsing/rate-limits/google-safe-browsing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-safe-browsing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-safe-browsing/finops/google-safe-browsing-finops.yml
  title: ''
  type: FinOps
  url: finops/google-safe-browsing-finops.yml
- group: other
  href: https://artifacts.apis.io/google-safe-browsing/capabilities/google-safe-browsing-capability-edges.yml
  title: Google Safe Browsing Business Capability Map
  type: CapabilityMap
  url: capabilities/google-safe-browsing-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-safe-browsing/overview
- group: agent
  href: https://artifacts.apis.io/google-safe-browsing/agentic-access/google-safe-browsing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-safe-browsing-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-safe-browsing/security/google-safe-browsing-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-safe-browsing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-safe-browsing/security/google-safe-browsing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-safe-browsing-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-safe-browsing/authentication/google-safe-browsing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-safe-browsing-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/google
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/safe-browsing
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/safe-browsing/v4/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/safe-browsing
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/safe-browsing/v4/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-safe-browsing/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: commercial
  href: https://artifacts.apis.io/google-safe-browsing/terms/google-safe-browsing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-safe-browsing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-safe-browsing/eligibility/google-safe-browsing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-safe-browsing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-safe-browsing/ai-preferences/google-safe-browsing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-safe-browsing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-safe-browsing/data-license/google-safe-browsing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-safe-browsing-data-license.yml
- group: other
  href: https://artifacts.apis.io/google-safe-browsing/privacy/google-safe-browsing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-safe-browsing-privacy-policy.yml
created: '2026-03-13'
description: The Google Safe Browsing API enables client applications to check web resources (most commonly URLs) against Google-generated lists of unsafe web resources including malware, social engineering, unwanted software, and potentially harmful applications.
finops:
- has_sources: true
  method: derived
  name: Google Safe Browsing Finops
  primary_unit: ''
  service_category: ''
  slug: google-safe-browsing-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-safe-browsing.png
json_schemas:
- name: Google Safe Browsing Threat Match
  property_count: 6
  slug: ThreatMatch
- name: GoogleCloudWebriskV1ComputeThreatListDiffResponse
  property_count: 6
  slug: google-safe-browsing-google-cloud-webrisk-v1-compute-threat-list-diff-response
- name: GoogleCloudWebriskV1SearchHashesResponse
  property_count: 2
  slug: google-safe-browsing-google-cloud-webrisk-v1-search-hashes-response
- name: GoogleCloudWebriskV1SearchUrisResponse
  property_count: 1
  slug: google-safe-browsing-google-cloud-webrisk-v1-search-uris-response
- name: GoogleCloudWebriskV1Submission
  property_count: 1
  slug: google-safe-browsing-google-cloud-webrisk-v1-submission
- name: GoogleLongrunningCancelOperationRequest
  property_count: 0
  slug: google-safe-browsing-google-longrunning-cancel-operation-request
- name: GoogleLongrunningListOperationsResponse
  property_count: 3
  slug: google-safe-browsing-google-longrunning-list-operations-response
- name: GoogleLongrunningOperation
  property_count: 5
  slug: google-safe-browsing-google-longrunning-operation
- name: GoogleProtobufEmpty
  property_count: 0
  slug: google-safe-browsing-google-protobuf-empty
- name: GoogleSecuritySafebrowsingV5BatchGetHashListsResponse
  property_count: 1
  slug: google-safe-browsing-google-security-safebrowsing-v5-batch-get-hash-lists-response
- name: GoogleSecuritySafebrowsingV5HashList
  property_count: 11
  slug: google-safe-browsing-google-security-safebrowsing-v5-hash-list
- name: GoogleSecuritySafebrowsingV5ListHashListsResponse
  property_count: 2
  slug: google-safe-browsing-google-security-safebrowsing-v5-list-hash-lists-response
- name: GoogleSecuritySafebrowsingV5SearchHashesResponse
  property_count: 2
  slug: google-safe-browsing-google-security-safebrowsing-v5-search-hashes-response
- name: GoogleSecuritySafebrowsingV5SearchUrlsResponse
  property_count: 2
  slug: google-safe-browsing-google-security-safebrowsing-v5-search-urls-response
jsonld:
- class_count: 9
  name: context Context
  property_count: 1
  slug: context
- class_count: 29
  name: Google Safe Browsing Context
  property_count: 62
  slug: google-safe-browsing-context
layout: provider
modified: '2026-05-19'
name: Google Safe Browsing
nav: Providers
network: true
overview: 'Google Safe Browsing publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Hashes API, Hash List API, Hash Lists API, and 4 more. Tagged areas include Google, Malware, Safe Browsing, Security, and Threats.


  The Google Safe Browsing catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Safe Browsing''s developer surface includes sandbox, authentication, developer portal, getting-started guide, documentation, and 38 more developer resources.'
plans:
- name: Google Safe Browsing Plans Pricing
  plan_count: 4
  slug: google-safe-browsing-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 6
  name: Google Safe Browsing Rate Limits
  slug: google-safe-browsing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Safe Browsing — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-safe-browsing-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Safe Browsing API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: google-safe-browsing-rules
scopes:
- name: Google Safe Browsing Scopes
  scope_count: 1
  slug: google-safe-browsing-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.89
  coverage:
    artifact_dirs: 43
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 78.6
    developer_ergonomics: 57.0
    discoverability: 89.3
    operational_transparency: 57.1
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-safe-browsing/google-safe-browsing-2026-06-20T182229.png
security:
- kind: authentication
  name: Google Safe Browsing Authentication
  slug: google-safe-browsing-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Google Safe Browsing Domain Security
  slug: google-safe-browsing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Safe Browsing Vulnerability Disclosure
  slug: google-safe-browsing-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-safe-browsing
tags:
- Google
- Malware
- Safe Browsing
- Security
- Threats
- URLs
website: https://www.google.com/
---
