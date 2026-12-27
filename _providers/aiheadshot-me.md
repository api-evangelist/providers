---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: aiheadshot.me Agentic Access
  operation_count: 2
  slug: aiheadshot-me-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://aiheadshot.me/v1
  baseurl_source: declared
  description: The Health API from aiheadshot.me, for health.
  name: aiheadshot.me Health API
  slug: aiheadshot-me-health-api
- baseURL: https://aiheadshot.me/v1
  baseurl_source: declared
  description: The Me API from aiheadshot.me, for me.
  name: aiheadshot.me Me API
  slug: aiheadshot-me-me-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/aiheadshot-me/agentic-access/aiheadshot-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aiheadshot-me-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/aiheadshot-me/plans/aiheadshot-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiheadshot-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aiheadshot-me/rules/aiheadshot-me-rules.yml
  title: ''
  type: Spectral
  url: rules/aiheadshot-me-rules.yml
- group: design
  href: https://artifacts.apis.io/aiheadshot-me/json-ld/aiheadshot-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aiheadshot-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/aiheadshot-me/vocabulary/aiheadshot-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aiheadshot-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aiheadshot-me/data-model/aiheadshot-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aiheadshot-me-data-model.yml
- group: auth
  href: https://artifacts.apis.io/aiheadshot-me/authentication/aiheadshot-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiheadshot-me-authentication.yml
- group: design
  href: https://artifacts.apis.io/aiheadshot-me/errors/aiheadshot-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiheadshot-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aiheadshot-me/conformance/aiheadshot-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiheadshot-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aiheadshot-me/llms/aiheadshot-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiheadshot-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiheadshot-me/well-known/aiheadshot-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiheadshot-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiheadshot-me/hosts/aiheadshot-me-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aiheadshot-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiheadshot-me/vendors/aiheadshot-me-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aiheadshot-me-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://aiheadshot.me/security
- group: docs
  title: ''
  type: APIReference
  url: https://aiheadshot.me/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/aiheadshot-me/scopes/aiheadshot-me-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aiheadshot-me-scopes.yml
- group: auth
  href: https://artifacts.apis.io/aiheadshot-me/security/aiheadshot-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiheadshot-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiheadshot.me
- group: docs
  title: ''
  type: Documentation
  url: https://aiheadshot.me/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://aiheadshot.me/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiheadshot.me/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiheadshot.me/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://aiheadshot.me/support
- group: company
  title: ''
  type: About
  url: https://aiheadshot.me/about
created: '2026-12-23'
description: AI Headshot Generator provides a service that transforms user‑submitted selfies into professional‑style headshots. Users upload a few photos, the AI ranks the best eight results and refunds any that do not meet quality standards. Plans start at $19 with a free trial, and the service offers various packs for individuals, teams, and enterprises. Photos are deleted after 30 days and are not used to train the AI model.
image: https://aiheadshot.me/preview.png
jsonld:
- class_count: 2
  name: Aiheadshot Me Context
  property_count: 9
  slug: aiheadshot-me-context
layout: provider
modified: '2026-12-23'
name: aiheadshot.me
nav: Providers
network: true
overview: 'aiheadshot.me publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Health API and Me API. Tagged areas include AI headshots and Professional photography.


  The aiheadshot.me catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  aiheadshot.me''s developer surface includes authentication, API reference, documentation, pricing, support, and 19 more developer resources.'
plans:
- name: aiheadshot.me Plans Pricing
  plan_count: 9
  slug: aiheadshot-me-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: aiheadshot.me API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: aiheadshot-me-rules
scopes:
- name: aiheadshot.me Scopes
  scope_count: 2
  slug: aiheadshot-me-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    base: 44.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.09
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 57.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: aiheadshot.me Authentication
  slug: aiheadshot-me-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: aiheadshot.me Domain Security
  slug: aiheadshot-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiheadshot-me
tags:
- AI headshots
- Professional photography
website: https://aiheadshot.me
---
