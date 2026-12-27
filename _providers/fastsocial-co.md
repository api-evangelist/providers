---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FastSocial Agentic Access
  operation_count: 1
  slug: fastsocial-co-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: FastSocial Instagram Data API provides read‑only access to public Instagram profile and post data.
  name: Instagram Data API
  slug: instagram-data-api
- baseURL: https://data.fastsocial.co
  baseurl_source: declared
  description: The Profiles API from FastSocial, for profiles.
  name: FastSocial Profiles API
  slug: fastsocial-co-profiles-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/fastsocial-co/capabilities/fastsocial-co-capability-edges.yml
  title: FastSocial Business Capability Map
  type: CapabilityMap
  url: capabilities/fastsocial-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fastsocial-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/fastsocial-co/security/fastsocial-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fastsocial-co-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/fastsocial-co/conformance/fastsocial-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fastsocial-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fastsocial-co/llms/fastsocial-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastsocial-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/fastsocial-co/well-known/fastsocial-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fastsocial-co-security.txt
- group: agent
  href: https://artifacts.apis.io/fastsocial-co/well-known/fastsocial-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fastsocial-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/fastsocial-co/hosts/fastsocial-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fastsocial-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/fastsocial-co/vendors/fastsocial-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fastsocial-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fastsocial.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fastsocial.co/privacy
- group: company
  title: ''
  type: Blog
  url: https://fastsocial.co/blog
- group: docs
  title: ''
  type: APIReference
  url: https://fastsocial.co/instagram-api/docs
- group: auth
  href: https://artifacts.apis.io/fastsocial-co/security/fastsocial-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fastsocial-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fastsocial-co/security/fastsocial-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastsocial-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fastsocial.co/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://fastsocial.co/openapi.json
  - status: null
    url: https://data.fastsocial.co/openapi.json
  - status: 401
    url: https://data.fastsocial.co/mcp
  - status: 200
    url: https://fastsocial.co/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: FastSocial is a SaaS platform that sells Instagram followers, likes, views, and comments with drip‑feed delivery. It offers a public API for retrieving Instagram profile and post data, targeting marketers and social media managers seeking growth automation.
image: https://fastsocial.co/static/assets/og-card.jpg
json_schemas:
- name: Meta
  property_count: 0
  slug: fastsocial-co-meta
- name: Profile
  property_count: 0
  slug: fastsocial-co-profile
layout: provider
modified: '2026-11-08'
name: FastSocial
nav: Providers
network: true
overview: 'FastSocial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Profiles API, and 1 more. Tagged areas include Social Media, Marketing, Instagram, and Software-as-a-Service.


  The FastSocial catalog on APIs.io includes 1 Spectral governance ruleset.


  FastSocial''s developer surface includes engineering blog, API reference, and 14 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: FastSocial API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: fastsocial-co-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 26.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.9
  coverage:
    artifact_dirs: 20
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 35.7
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: FastSocial Domain Security
  slug: fastsocial-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FastSocial Vulnerability Disclosure
  slug: fastsocial-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fastsocial-co
tags:
- Social Media
- Marketing
- Instagram
- Software-as-a-Service
website: https://fastsocial.co/
---
