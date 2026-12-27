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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/namecardai/llms/namecardai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namecardai-llms.txt
- group: other
  href: https://artifacts.apis.io/namecardai/hosts/namecardai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/namecardai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/namecardai/security/namecardai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namecardai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://namecard.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://namecard.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://namecard.ai/conditions
- group: start
  title: ''
  type: SignUp
  url: https://ws.namecard.ai/nl-match
coverage:
  checked: '2026-12-23'
  detail: Unable to retrieve OpenAPI spec from known API hosts (api.namecard.ai) despite probing standard endpoints.
  evidence:
  - status: unreachable
    url: https://api.namecard.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Namecard.ai provides an AI‑powered platform that creates, manages, and shares digital business cards. Leveraging machine‑learning, it enables users to generate personalized card designs, track interactions, and integrate contact data with CRM systems. The service targets professionals and enterprises seeking modern networking tools, offering APIs for card creation, analytics, and real‑time updates. Backed by Y‑Combinator, Namecard.ai aims to streamline professional connections through intelligent digital solutions.
image: https://namecard.ai/og-image.jpg
layout: provider
modified: '2026-12-23'
name: Namecard.ai
nav: Providers
network: true
overview: 'Namecard.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Digital Cards, CRM, and Networking.


  Namecard.ai''s developer surface includes signup flow and 6 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 19.5
      score: 7.3
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Namecard.ai Domain Security
  slug: namecardai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: namecardai
tags:
- Company
- Artificial Intelligence
- Digital Cards
- CRM
- Networking
- Software-as-a-Service
website: https://namecard.ai/
---
