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
    dry_run_mode: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Google BeyondCorp Agentic Access
  operation_count: 46
  slug: google-beyondcorp-agentic-access
  summary_line: 46 operations · 23 acting
api_count: 2
apis:
- baseURL: https://beyondcorp.googleapis.com
  baseurl_source: declared
  description: The Organizations API from Google BeyondCorp — 3 operation(s) for organizations.
  name: Google BeyondCorp Organizations API
  slug: google-beyondcorp-organizations-api
- baseURL: https://beyondcorp.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google BeyondCorp — 32 operation(s) for projects.
  name: Google BeyondCorp Projects API
  slug: google-beyondcorp-projects-api
artifact_total: 18
collections:
- collection_type: open
  name: Google BeyondCorp API
  slug: open-beyondcorp-api
- collection_type: open
  name: Google BeyondCorp AppConnections API
  slug: open-google-beyondcorp-appconnections-api
- collection_type: open
  name: Google BeyondCorp AppConnections AppConnectors API
  slug: open-google-beyondcorp-appconnectors-api
- collection_type: open
  name: Google BeyondCorp AppConnections SecurityGateways API
  slug: open-google-beyondcorp-securitygateways-api
common:
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: design
  href: https://artifacts.apis.io/google-beyondcorp/rules/google-beyondcorp-rules.yml
  title: ''
  type: Spectral
  url: rules/google-beyondcorp-rules.yml
- group: design
  href: https://artifacts.apis.io/google-beyondcorp/rules/google-beyondcorp-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-beyondcorp-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-beyondcorp/vocabulary/google-beyondcorp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-beyondcorp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-beyondcorp/data-model/google-beyondcorp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-beyondcorp-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-beyondcorp/errors/google-beyondcorp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-beyondcorp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-beyondcorp/conformance/google-beyondcorp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-beyondcorp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-beyondcorp/llms/google-beyondcorp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-beyondcorp-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-beyondcorp/well-known/google-beyondcorp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-beyondcorp-security.txt
- group: agent
  href: https://artifacts.apis.io/google-beyondcorp/well-known/google-beyondcorp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-beyondcorp-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-beyondcorp/hosts/google-beyondcorp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-beyondcorp-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-beyondcorp/packages/google-beyondcorp-packages.yml
  title: ''
  type: SDKs
  url: packages/google-beyondcorp-packages.yml
- group: build
  href: https://artifacts.apis.io/google-beyondcorp/packages/google-beyondcorp-packages.yml
  title: ''
  type: Packages
  url: packages/google-beyondcorp-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.google.com/accounts/TOS
- group: operate
  href: https://support.google.com/
  title: ''
  type: Support
  url: https://support.google.com/?utm_source=about&utm_medium=referral&utm_campaign=footer-link
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1580488676:1794444113504615
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.google.cn/chrome-enterprise-premium/docs/overview
- group: commercial
  href: https://artifacts.apis.io/google-beyondcorp/plans/google-beyondcorp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-beyondcorp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-beyondcorp/rate-limits/google-beyondcorp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-beyondcorp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-beyondcorp/finops/google-beyondcorp-finops.yml
  title: ''
  type: FinOps
  url: finops/google-beyondcorp-finops.yml
- group: other
  href: https://artifacts.apis.io/google-beyondcorp/capabilities/google-beyondcorp-capability-edges.yml
  title: Google BeyondCorp Business Capability Map
  type: CapabilityMap
  url: capabilities/google-beyondcorp-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-beyondcorp/agentic-access/google-beyondcorp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-beyondcorp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-beyondcorp/security/google-beyondcorp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-beyondcorp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-beyondcorp/security/google-beyondcorp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-beyondcorp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-beyondcorp/authentication/google-beyondcorp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-beyondcorp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-beyondcorp/scopes/google-beyondcorp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-beyondcorp-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/beyondcorp-enterprise/docs/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/beyondcorp-enterprise/pricing
- group: design
  href: https://artifacts.apis.io/google-beyondcorp/json-ld/google-beyondcorp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-beyondcorp-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
created: '2026-03-13'
description: Google BeyondCorp Enterprise is a zero-trust security platform that enables secure access to applications and resources without requiring a traditional VPN. It provides identity and context-aware access controls for enterprise resources, enabling organizations to implement zero-trust access policies across multi-cloud and on-premises environments using app connectors and client connectors.
finops:
- has_sources: false
  method: generated
  name: Google BeyondCorp Finops
  primary_unit: request
  service_category: API
  slug: google-beyondcorp-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-beyondcorp.png
json_schemas:
- name: Google BeyondCorp App Connection
  property_count: 11
  slug: google-beyondcorp-app-connection
jsonld:
- class_count: 0
  name: Google Beyondcorp Context
  property_count: 4
  slug: google-beyondcorp-context
layout: provider
modified: '2026-11-11'
name: Google BeyondCorp
nav: Providers
network: true
overview: 'Google BeyondCorp is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Organizations API and Projects API. Tagged areas include Access Control, Enterprise Security, Identity, Security, and VPN Alternative.


  The Google BeyondCorp catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google BeyondCorp''s developer surface includes support, sandbox, documentation, authentication, getting-started guide, pricing, and 29 more developer resources.'
plans:
- name: Google BeyondCorp Plans Pricing
  plan_count: 3
  slug: google-beyondcorp-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Google BeyondCorp Rate Limits
  slug: google-beyondcorp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google BeyondCorp — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-beyondcorp-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Google BeyondCorp API Rules
  rule_count: 68
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 9
  slug: google-beyondcorp-rules
scopes:
- name: Google BeyondCorp Scopes
  scope_count: 1
  slug: google-beyondcorp-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 53.7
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
    base: 50.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.74
  coverage:
    artifact_dirs: 30
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 55.8
    discoverability: 83.9
    operational_transparency: 21.4
  previous_composite: 53.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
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
screenshot: https://apis.io/screenshots/google-beyondcorp/google-beyondcorp-2026-06-20T182023.png
security:
- kind: authentication
  name: Google BeyondCorp Authentication
  slug: google-beyondcorp-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google BeyondCorp Domain Security
  slug: google-beyondcorp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google BeyondCorp Vulnerability Disclosure
  slug: google-beyondcorp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-beyondcorp
tags:
- Access Control
- Enterprise Security
- Identity
- Security
- VPN Alternative
- Zero Trust
website: https://www.google.com/
---
