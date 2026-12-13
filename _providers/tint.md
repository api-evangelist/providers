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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Tint Agentic Access
  operation_count: 41
  slug: tint-agentic-access
  summary_line: 41 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.tint.ai/v2
  baseurl_source: declared
  description: Claims handling from FNOL through settlement.
  name: Tint Claims API
  slug: tint-claims-api
- baseURL: https://api.tint.ai/v2
  baseurl_source: declared
  description: Decision Engine decisions and Score Module scores.
  name: Tint Decisions API
  slug: tint-decisions-api
- baseURL: https://api.tint.ai/v2
  baseurl_source: declared
  description: Policy lifecycle and endorsements.
  name: Tint Policies API
  slug: tint-policies-api
- baseURL: https://api.tint.ai/v2
  baseurl_source: declared
  description: Insurance products (programs) and plans.
  name: Tint Programs API
  slug: tint-programs-api
- baseURL: https://api.tint.ai/v2
  baseurl_source: declared
  description: Questionnaire definitions attached to policies.
  name: Tint Questionnaires API
  slug: tint-questionnaires-api
- baseURL: https://api.tint.ai/v2
  baseurl_source: declared
  description: Rated plan quotes for a policy.
  name: Tint Quotes API
  slug: tint-quotes-api
artifact_total: 20
collections:
- collection_type: open
  name: Tint Claims API
  slug: open-tint-claims-api
- collection_type: open
  name: Tint Claims Decisions API
  slug: open-tint-decisions-api
- collection_type: open
  name: Tint Claims Policies API
  slug: open-tint-policies-api
- collection_type: open
  name: Tint Claims Programs API
  slug: open-tint-programs-api
- collection_type: open
  name: Tint Claims Questionnaires API
  slug: open-tint-questionnaires-api
- collection_type: open
  name: Tint Claims Quotes API
  slug: open-tint-quotes-api
- collection_type: open
  name: Tint API
  slug: open-tint
common:
- group: company
  title: ''
  type: Blog
  url: https://www.tint.ai/blog
- group: other
  href: https://artifacts.apis.io/tint/capabilities/tint-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/tint-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tint/agentic-access/tint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tint/security/tint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tint/authentication/tint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tint-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tint-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tint-ai
- group: company
  title: ''
  type: Website
  url: https://www.tint.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tint.ai
- group: commercial
  href: https://artifacts.apis.io/tint/plans/tint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tint/rate-limits/tint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tint/finops/tint-finops.yml
  title: ''
  type: FinOps
  url: finops/tint-finops.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/tint-ai/tint-ai.github.io
created: '2026-06-25'
description: Tint is an embedded protection / insurance-as-a-service infrastructure provider whose Hermes platform lets tech platforms launch and operate embedded insurance programs. The Tint API v2 exposes programmatic quoting, binding, policy lifecycle management, endorsements, claims, payments, and webhooks under a single Bearer-authenticated REST surface at https://api.tint.ai/v2.
finops:
- has_sources: true
  method: generated
  name: Tint Finops
  primary_unit: ''
  service_category: Insurance and Financial Services
  slug: tint-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tint.png
layout: provider
modified: '2026-10-06'
name: Tint
nav: Providers
network: true
overview: 'Tint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Claims API, Decisions API, Policies API, and 3 more. Tagged areas include Insurance, Embedded Insurance, Insurtech, Insurance As A Service, and Protection.


  The Tint catalog on APIs.io includes 1 Spectral governance ruleset.


  Tint''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Tint Plans Pricing
  plan_count: 1
  slug: tint-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Tint Rate Limits
  slug: tint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Tint API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: tint-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 16.6
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.84
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 29.5
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 24.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tint/tint-2026-09-02T163811.png
security:
- kind: authentication
  name: Tint Authentication
  slug: tint-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tint Domain Security
  slug: tint-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tint
tags:
- Insurance
- Embedded Insurance
- Insurtech
- Insurance As A Service
- Protection
website: https://www.tint.ai
---
