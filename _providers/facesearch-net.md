---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FaceSearch Agentic Access
  operation_count: 1
  slug: facesearch-net-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Reverse face search service API (paid, returns 402 for unpaid requests). Provides credit checkout endpoint.
  name: FaceSearch API
  slug: facesearch-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/facesearch-net/agentic-access/facesearch-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/facesearch-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/facesearch-net/plans/facesearch-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/facesearch-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/facesearch-net/rules/facesearch-net-rules.yml
  title: ''
  type: Spectral
  url: rules/facesearch-net-rules.yml
- group: auth
  href: https://artifacts.apis.io/facesearch-net/security/facesearch-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/facesearch-net-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/facesearch-net/conformance/facesearch-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facesearch-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/facesearch-net/llms/facesearch-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facesearch-net-llms.txt
- group: other
  href: https://artifacts.apis.io/facesearch-net/a2a/facesearch-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/facesearch-net-a2a.yml
- group: auth
  href: https://artifacts.apis.io/facesearch-net/well-known/facesearch-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/facesearch-net-security.txt
- group: agent
  href: https://artifacts.apis.io/facesearch-net/well-known/facesearch-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/facesearch-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/facesearch-net/hosts/facesearch-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facesearch-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/facesearch-net/vendors/facesearch-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/facesearch-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://facesearch.net/terms
- group: operate
  title: ''
  type: Support
  url: https://facesearch.net/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://facesearch.net/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://facesearch.net/pricing
- group: start
  title: ''
  type: Login
  url: https://facesearch.net/login
- group: docs
  title: ''
  type: APIReference
  url: https://facesearch.net/rest-api
- group: auth
  href: https://artifacts.apis.io/facesearch-net/security/facesearch-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/facesearch-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/facesearch-net/security/facesearch-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facesearch-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://facesearch.net
- group: docs
  title: ''
  type: Documentation
  url: https://facesearch.net/llms.txt
created: '2026-12-08'
description: FaceSearch provides a reverse face search service where users upload a single photo and receive a list of public web pages, social media, and dating profiles where matching faces appear. The service uses facial embeddings to compare against an index of publicly reachable images, returning confidence scores. Uploads are transmitted over encrypted connections and are deleted within 24 hours after the search completes; descriptors are not retained, sold, or used to train models. FaceSearch does not search private accounts, does not confirm identity, and does not store personal data beyond the brief search session.
image: https://facesearch.net/og-image.png
layout: provider
modified: '2026-12-08'
name: FaceSearch
nav: Providers
network: true
overview: 'FaceSearch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Reverse-Search, Facial Recognition, and Privacy.


  The FaceSearch catalog on APIs.io includes 1 Spectral governance ruleset.


  FaceSearch''s developer surface includes support, pricing, API reference, documentation, and 17 more developer resources.'
plans:
- name: FaceSearch Plans Pricing
  plan_count: 7
  slug: facesearch-net-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: FaceSearch API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: facesearch-net-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 17.9
      score: 30.9
      weight: 0.15
    base: 29.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.02
  coverage:
    artifact_dirs: 15
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FaceSearch Domain Security
  slug: facesearch-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FaceSearch Vulnerability Disclosure
  slug: facesearch-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: facesearch-net
tags:
- Company
- Reverse-Search
- Facial Recognition
- Privacy
website: https://facesearch.net
---
