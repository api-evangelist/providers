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
  href: https://artifacts.apis.io/sealonix/llms/sealonix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sealonix-llms.txt
- group: other
  href: https://artifacts.apis.io/sealonix/hosts/sealonix-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sealonix-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sealonix/security/sealonix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sealonix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sealonix.com
coverage:
  checked: '2026-12-21'
  detail: No public developer program or API documentation found on the company's website.
  evidence:
  - status: 200
    url: https://sealonix.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Sealonix, Inc. is a privately held biomedical company based in Bedford, Massachusetts, focused on developing next‑generation hemostatic sealants using proprietary biomaterials. Founded in January 2023 by serial entrepreneur Dr. Amar Sawhney, the firm leverages extensive experience in hydrogel‑based medical devices to create sealant patches that rapidly achieve hemostasis in abdominopelvic surgeries. The company aims to address the growing need for effective bleeding control solutions in an aging surgical patient population, advancing both safety and cost‑effectiveness in operative care.
image: https://img1.wsimg.com/isteam/ip/c365a34f-4526-48f0-bc5e-28b3eb14ecd5/blob-fce0bfb.png
layout: provider
modified: '2026-12-21'
name: Sealonix
nav: Providers
network: true
overview: Sealonix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biomedical, Hemostatic, Sealants, and Medical Devices.
random_paper: 27
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.13
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sealonix Domain Security
  slug: sealonix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sealonix
tags:
- Company
- Biomedical
- Hemostatic
- Sealants
- Medical Devices
website: https://sealonix.com
---
