---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Whatfix Agentic Access
  operation_count: 9
  slug: whatfix-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- baseURL: https://whatfix.com/api/v1
  baseurl_source: declared
  description: The Analytics API from Whatfix — 4 operation(s) for analytics.
  name: Whatfix Analytics API
  slug: whatfix-analytics-api
- baseURL: https://whatfix.com/api/v1
  baseurl_source: declared
  description: The Content API from Whatfix — 1 operation(s) for content.
  name: Whatfix Content API
  slug: whatfix-content-api
- baseURL: https://whatfix.com/api/v1
  baseurl_source: declared
  description: The End Users API from Whatfix — 2 operation(s) for end users.
  name: Whatfix End Users API
  slug: whatfix-end-users-api
- baseURL: https://whatfix.com/api/v1
  baseurl_source: declared
  description: The Reports API from Whatfix — 1 operation(s) for reports.
  name: Whatfix Reports API
  slug: whatfix-reports-api
- baseURL: https://whatfix.com/api/v1
  baseurl_source: declared
  description: The Segments API from Whatfix — 1 operation(s) for segments.
  name: Whatfix Segments API
  slug: whatfix-segments-api
artifact_total: 29
collections:
- collection_type: open
  name: Whatfix Analytics API
  slug: open-whatfix-analytics-api
- collection_type: open
  name: Whatfix Analytics Content API
  slug: open-whatfix-content-api
- collection_type: open
  name: Whatfix Analytics End Users API
  slug: open-whatfix-end-users-api
- collection_type: open
  name: Whatfix Analytics Reports API
  slug: open-whatfix-reports-api
- collection_type: open
  name: Whatfix Analytics Segments API
  slug: open-whatfix-segments-api
- collection_type: open
  name: Whatfix API
  slug: open-whatfix
common:
- group: other
  href: https://artifacts.apis.io/whatfix/capabilities/whatfix-capability-edges.yml
  title: Whatfix Business Capability Map
  type: CapabilityMap
  url: capabilities/whatfix-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/whatfix/agentic-access/whatfix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whatfix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whatfix/security/whatfix-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/whatfix-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/whatfix/security/whatfix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatfix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/whatfix/authentication/whatfix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whatfix-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whatfix
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whatfix
- group: company
  title: ''
  type: Website
  url: https://whatfix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.whatfix.com/
- group: commercial
  href: https://artifacts.apis.io/whatfix/plans/whatfix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whatfix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whatfix/rate-limits/whatfix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whatfix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whatfix/finops/whatfix-finops.yml
  title: ''
  type: FinOps
  url: finops/whatfix-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://whatfix.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://whatfix.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/whatfix/compliance/whatfix-compliance.yml
  title: ''
  type: Attestations
  url: compliance/whatfix-compliance.yml
created: '2026-05-08'
description: Whatfix is a Digital Adoption Platform that delivers in-app guidance, self-help, and product analytics to drive software adoption and user productivity.
examples:
- key_count: 2
  name: Whatfix Get Flow Analytics Example
  slug: whatfix-get-flow-analytics-example
- key_count: 2
  name: Whatfix List Content Example
  slug: whatfix-list-content-example
- key_count: 2
  name: Whatfix List End Users Example
  slug: whatfix-list-end-users-example
- key_count: 2
  name: Whatfix Upsert End User Example
  slug: whatfix-upsert-end-user-example
finops:
- has_sources: true
  method: generated
  name: Whatfix Finops
  primary_unit: ''
  service_category: Product
  slug: whatfix-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whatfix.png
json_schemas:
- name: Whatfix Content
  property_count: 8
  slug: whatfix-content
- name: Whatfix End User
  property_count: 6
  slug: whatfix-end-user
json_structures:
- name: Whatfix Content Structure
  property_count: 0
  slug: whatfix-content-structure
- name: Whatfix End User Structure
  property_count: 0
  slug: whatfix-end-user-structure
jsonld:
- class_count: 38
  name: Whatfix Context
  property_count: 0
  slug: whatfix-context
layout: provider
modified: '2026-05-19'
name: Whatfix
nav: Providers
network: true
overview: 'Whatfix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Analytics API, Content API, End Users API, and 2 more. Tagged areas include Digital Adoption, In-App Guidance, Onboarding, Analytics, and Self-Help.


  The Whatfix catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Whatfix''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Whatfix Plans Pricing
  plan_count: 1
  slug: whatfix-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Whatfix Rate Limits
  slug: whatfix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Whatfix — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: whatfix-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Whatfix API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: whatfix-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 30.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.12
  coverage:
    artifact_dirs: 23
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 59.9
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/whatfix/whatfix-2026-06-20T201422.png
security:
- kind: authentication
  name: Whatfix Authentication
  slug: whatfix-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Whatfix Domain Security
  slug: whatfix-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Whatfix Trust Center
  slug: whatfix-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR, CSA STAR
slug: whatfix
tags:
- Digital Adoption
- In-App Guidance
- Onboarding
- Analytics
- Self-Help
website: https://whatfix.com/
---
