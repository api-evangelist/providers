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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Documo Agentic Access
  operation_count: 13
  slug: documo-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.documo.com/v1
  baseurl_source: declared
  description: Read account profile and settings.
  name: Documo Account API
  slug: documo-account-api
- baseURL: https://api.documo.com/v1
  baseurl_source: declared
  description: Send, resend, retrieve, list, and download faxes.
  name: Documo Fax API
  slug: documo-fax-api
- baseURL: https://api.documo.com/v1
  baseurl_source: declared
  description: Search, provision, list, and release inbound fax numbers.
  name: Documo Numbers API
  slug: documo-numbers-api
- baseURL: https://api.documo.com/v1
  baseurl_source: declared
  description: Manage webhook subscriptions for fax and number events.
  name: Documo Webhooks API
  slug: documo-webhooks-api
artifact_total: 17
collections:
- collection_type: open
  name: Documo Account API
  slug: open-documo-account-api
- collection_type: open
  name: Documo Account Fax API
  slug: open-documo-fax-api
- collection_type: open
  name: Documo Account Numbers API
  slug: open-documo-numbers-api
- collection_type: open
  name: Documo Account Webhooks API
  slug: open-documo-webhooks-api
- collection_type: open
  name: Documo API
  slug: open-documo
common:
- group: other
  href: https://artifacts.apis.io/documo/capabilities/documo-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/documo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/documo/agentic-access/documo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/documo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/documo/security/documo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/documo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/documo/security/documo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/documo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/documo/authentication/documo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/documo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/documo
- group: company
  title: ''
  type: Website
  url: https://www.documo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.documo.com/
- group: commercial
  href: https://artifacts.apis.io/documo/plans/documo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/documo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/documo/rate-limits/documo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/documo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/documo/finops/documo-finops.yml
  title: ''
  type: FinOps
  url: finops/documo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.documo.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/documo/compliance/documo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/documo-compliance.yml
created: '2026-06-21'
description: Documo (mFax) is a cloud fax and document delivery platform. The Documo REST API lets developers send and receive faxes, provision and manage fax numbers, subscribe to delivery events via webhooks, and manage account resources over a JSON/HTTPS interface secured with an API key.
finops:
- has_sources: true
  method: generated
  name: Documo Finops
  primary_unit: ''
  service_category: Communications and Document Delivery
  slug: documo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/documo.png
layout: provider
modified: '2026-06-21'
name: Documo
nav: Providers
network: true
overview: 'Documo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Fax API, Numbers API, and 1 more. Tagged areas include Fax, Cloud Fax, Document Delivery, HIPAA, and Communications.


  The Documo catalog on APIs.io includes 1 Spectral governance ruleset.


  Documo''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Documo Plans Pricing
  plan_count: 5
  slug: documo-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: Documo Rate Limits
  slug: documo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Documo API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: documo-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.34
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 58.8
    developer_ergonomics: 28.6
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/documo/documo-2026-07-25T212222.png
security:
- kind: authentication
  name: Documo Authentication
  slug: documo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Documo Domain Security
  slug: documo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Documo Trust Center
  slug: documo-trust-center
  summary_line: SOC 2, HIPAA
slug: documo
tags:
- Fax
- Cloud Fax
- Document Delivery
- HIPAA
- Communications
website: https://www.documo.com/
---
