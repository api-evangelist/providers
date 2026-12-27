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
- group: other
  href: https://artifacts.apis.io/tearsolutions/hosts/tearsolutions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tearsolutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/tearsolutions/vendors/tearsolutions-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tearsolutions-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://tearsolutions.com/category/news/
- group: company
  title: ''
  type: Blog
  url: https://tearsolutions.com/blog/
- group: auth
  href: https://artifacts.apis.io/tearsolutions/security/tearsolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tearsolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tearsolutions.com
coverage:
  checked: '2026-12-23'
  detail: The public website provides no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://tearsolutions.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Tearsolutions is a biopharmaceutical company focused on developing peptide‑based therapies for ocular surface diseases. Their lead product, Lacripep™, is a first‑in‑class topical treatment derived from the Lacritin protein, aiming to restore tear film health and alleviate symptoms of conditions such as dry eye and Sjögren’s syndrome. The company conducts clinical trials and publishes scientific research to advance eye‑health therapeutics.
image: https://tearsolutions.com/wp-content/uploads/2021/02/q1.jpg
layout: provider
modified: '2026-12-23'
name: Tear Solutions
nav: Providers
network: true
overview: 'Tear Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biopharma, Ocular Health, Peptide Therapy, Clinical Trials, and Dry Eye.


  Tear Solutions'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.78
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tear Solutions Domain Security
  slug: tearsolutions-domain-security
  summary_line: TLSv1.3
slug: tearsolutions
tags:
- Biopharma
- Ocular Health
- Peptide Therapy
- Clinical Trials
- Dry Eye
website: https://tearsolutions.com
---
