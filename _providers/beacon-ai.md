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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Beacon AI provides AI-powered aviation assistance APIs. Documentation is not publicly available.
  name: Beacon AI API
  slug: beacon-ai-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/beacon-ai/security/beacon-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/beacon-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/beacon-ai/llms/beacon-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beacon-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/beacon-ai/well-known/beacon-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beacon-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/beacon-ai/well-known/beacon-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beacon-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/beacon-ai/hosts/beacon-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beacon-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beaconai.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beaconai.co/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://beaconai.co/news
- group: auth
  href: https://artifacts.apis.io/beacon-ai/security/beacon-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/beacon-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/beacon-ai/security/beacon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beacon-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beaconai.co
coverage:
  checked: '2026-12-10'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other contract was found despite probing known API hosts.
  evidence:
  - status: 403
    url: https://api.beaconai.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Beacon AI develops physical artificial intelligence solutions for professional aviation, offering hardware‑lite pilot assistance autonomy. Their Aviation Autonomy 2.0 platform acts as a safety net and co‑pilot, delivering real‑time decision support, coaching, and augmentation for commercial and military crews. Founded in 2021 and backed by Costanoa Ventures, the company serves U.S. defense contracts and commercial airlines, aiming to make flight operations safer and more efficient through AI‑driven insights and automation.
image: https://framerusercontent.com/assets/DmWAzexOOe8IM0EVnDpJM9SyU.jpg
layout: provider
modified: '2026-12-10'
name: Beacon AI
nav: Providers
network: true
overview: Beacon AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Artificial Intelligence, Pilot Assistance, and Autonomy.
random_paper: 23
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 76.8
    operational_transparency: 9.5
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Beacon AI Domain Security
  slug: beacon-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Beacon AI Vulnerability Disclosure
  slug: beacon-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: beacon-ai
tags:
- Company
- Aviation
- Artificial Intelligence
- Pilot Assistance
- Autonomy
website: https://beaconai.co
---
