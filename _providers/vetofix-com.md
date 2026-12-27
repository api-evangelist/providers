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
  href: https://artifacts.apis.io/vetofix-com/llms/vetofix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vetofix-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vetofix-com/hosts/vetofix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vetofix-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vetofix-com/security/vetofix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vetofix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vetofix.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://vetofix.com/preise/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vetofix.com/impressum.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vetofix.com/datenschutz.html
- group: operate
  title: ''
  type: Support
  url: https://vetofix.com/faq.html
coverage:
  checked: '2026-11-28'
  detail: The provider's website offers HTML docs but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://vetofix.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Vetofix provides mobile practice management software for veterinarians, enabling offline‑first patient records, treatment documentation, and on‑site invoicing (GOT) during house visits. The app works on Android, iPhone, iPad, macOS, Windows, Linux and ChromeOS, supporting both native and web‑app experiences for mobile veterinary practices.
image: https://vetofix.com/og-vetofix.png
layout: provider
modified: '2026-11-28'
name: Vetofix
nav: Providers
network: true
overview: 'Vetofix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Veterinary, Mobile App, Practice Management, Offline-First, and Healthcare.


  Vetofix''s developer surface includes pricing, support, and 6 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 11.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vetofix Domain Security
  slug: vetofix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vetofix-com
tags:
- Veterinary
- Mobile App
- Practice Management
- Offline-First
- Healthcare
website: https://vetofix.com/
---
