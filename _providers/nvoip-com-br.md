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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/nvoip-com-br/well-known/nvoip-com-br-nvoip-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nvoip-com-br-nvoip-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.nvoip.com.br/seguranca/#divulgacao-responsavel
- group: agent
  href: https://artifacts.apis.io/nvoip-com-br/llms/nvoip-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nvoip-com-br-llms.txt
- group: auth
  href: https://artifacts.apis.io/nvoip-com-br/well-known/nvoip-com-br-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nvoip-com-br-www-security.txt
- group: auth
  href: https://artifacts.apis.io/nvoip-com-br/well-known/nvoip-com-br-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nvoip-com-br-security.txt
- group: auth
  href: https://artifacts.apis.io/nvoip-com-br/well-known/nvoip-com-br-painel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nvoip-com-br-painel-security.txt
- group: agent
  href: https://artifacts.apis.io/nvoip-com-br/well-known/nvoip-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nvoip-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/nvoip-com-br/hosts/nvoip-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nvoip-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/nvoip-com-br/vendors/nvoip-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nvoip-com-br-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nvoip.com.br/politica-de-privacidade/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nvoip
- group: company
  title: ''
  type: Blog
  url: https://www.nvoip.com.br/blog/
- group: auth
  href: https://artifacts.apis.io/nvoip-com-br/security/nvoip-com-br-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nvoip-com-br-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nvoip-com-br/security/nvoip-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nvoip-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nvoip.com.br/
coverage:
  checked: '2026-11-20'
  detail: API reference page renders HTML with no machine‑readable OpenAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://www.nvoip.com.br/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: 'nvoip-com-br is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.nvoip.com.br/wp-content/uploads/nvoip-social-20260908/home-8a5edab2.jpg
layout: provider
modified: '2026-11-20'
name: Nvoip
nav: Providers
network: true
overview: 'Nvoip is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Omnichannel, WhatsApp API, Voicebot, and Chatbots.


  Nvoip''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 17.9
      score: 20.4
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.21
  coverage:
    artifact_dirs: 11
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nvoip Domain Security
  slug: nvoip-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nvoip Vulnerability Disclosure
  slug: nvoip-com-br-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nvoip-com-br
tags:
- Omnichannel
- WhatsApp API
- Voicebot
- Chatbots
website: https://nvoip.com.br/
---
