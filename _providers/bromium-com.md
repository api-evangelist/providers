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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bromium API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: Bromium API
  slug: bromium-com-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/bromium-com/vendors/bromium-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bromium-com-vendors.yml
- group: design
  href: https://artifacts.apis.io/bromium-com/rules/bromium-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bromium-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bromium-com/vocabulary/bromium-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bromium-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bromium-com/conformance/bromium-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bromium-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/bromium-com/hosts/bromium-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bromium-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hp.com/us-en/terms-of-use.html
- group: auth
  title: ''
  type: Security
  url: https://www.hp.com/us-en/security/whyhp.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hp.com/us-en/privacy/privacy-central.html
- group: docs
  title: ''
  type: Documentation
  url: https://developers.hp.com/
- group: auth
  href: https://artifacts.apis.io/bromium-com/security/bromium-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bromium-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bromium.com
coverage:
  checked: '2026-12-13'
  detail: The main site https://bromium.com returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://bromium.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: HP Wolf Security, part of HP, provides endpoint security solutions for enterprises, including hardware‑enforced malware prevention, threat containment, lost‑device protection, and printer resiliency. The portfolio supports HP and non‑HP PCs as well as HP printers, aiming to strengthen cyber‑resilience for distributed workforces.
image: https://www.hp.com/content/dam/sites/worldwide/dems/hp_og_image.jpg
layout: provider
modified: '2026-12-13'
name: Bromium
nav: Providers
network: true
overview: 'Bromium is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Endpoint Security, Cyber Resilience, Threat Containment, Device Management, and Printer Security.


  The Bromium catalog on APIs.io includes 1 Spectral governance ruleset.


  Bromium''s developer surface includes documentation and 10 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Bromium API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: bromium-com-rules
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 17.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.53
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 18.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bromium Domain Security
  slug: bromium-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bromium-com
tags:
- Endpoint Security
- Cyber Resilience
- Threat Containment
- Device Management
- Printer Security
- Enterprise Software
website: https://bromium.com
---
