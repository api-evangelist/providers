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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bioprotonics/llms/bioprotonics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bioprotonics-llms.txt
- group: other
  href: https://artifacts.apis.io/bioprotonics/hosts/bioprotonics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bioprotonics-hosts.yml
- group: other
  href: https://artifacts.apis.io/bioprotonics/vendors/bioprotonics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bioprotonics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bioprotonics/security/bioprotonics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bioprotonics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bioprotonics.com/
coverage:
  checked: '2026-09-28'
  detail: API spec endpoint returns no usable content, likely JavaScript-rendered docs.
  evidence:
  - status: URLError
    url: https://api.bioprotonics.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-28'
description: BioProtonics develops innovative MRI-based software methods, called Magnetic Resonance Histopathology (MRH), that non‑invasively measure tissue texture at the micro‑level to detect early disease stages. Their technology aims to provide safer, less invasive, more accurate diagnostics, reducing the need for surgical biopsies and enabling earlier therapy decisions.
layout: provider
modified: '2026-09-28'
name: BioProtonics
nav: Providers
network: true
overview: BioProtonics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Imaging, Diagnostics, Artificial Intelligence, and Healthcare.
random_paper: 27
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.62
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bioprotonics/bioprotonics-2026-10-11T102331.png
security:
- kind: domain-security
  name: BioProtonics Domain Security
  slug: bioprotonics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bioprotonics
tags:
- Company
- Medical Imaging
- Diagnostics
- Artificial Intelligence
- Healthcare
website: https://www.bioprotonics.com/
---
