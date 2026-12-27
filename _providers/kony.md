---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.kony.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.temenos.com/press_release/kony-is-now-temenos/ — a different registrable domain (kony.com -> temenos.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Website
  url: https://www.kony.com/
- group: docs
  title: Temenos Quantum documentation (successor to docs.kony.com)
  type: Documentation
  url: https://basecamp.temenos.com/s/quantum-documentation
- group: start
  title: Quantum Fabric Console
  type: Login
  url: https://manage.kony.com/
- group: design
  href: https://artifacts.apis.io/kony/lifecycle/kony-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kony-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/kony/security/kony-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kony-domain-security.yml
created: '2026-07-17'
description: Kony was a U.S. digital banking and low-code application platform company, best known for the Kony Quantum multiexperience development platform and the Kony DBX digital banking suite. Temenos acquired Kony and folded the digital banking business into Temenos Infinity and the Quantum platform into Temenos Quantum; non-banking Kony Quantum customers were transitioned to HCL Volt MX, managed by HCL Software. Kony no longer operates an independent developer program or public API. The kony.com apex and www hosts now redirect to the Temenos "Kony is now Temenos" announcement, docs.kony.com resolves to the Temenos Base Camp Quantum documentation, and only the authenticated Quantum Fabric Console at manage.kony.com is still served on the Kony domain. This profile is retained as an acquisition record pointing at its successors rather than as a live API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kony.png
layout: provider
modified: '2026-07-19'
name: Kony
nav: Providers
network: true
overview: 'Kony is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Low-Code, Mobile, Application Development, and Digital Banking.


  Kony''s developer surface includes documentation and 4 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 20.4
      score: 2.7
      weight: 0.15
    base: 8.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.15
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kony/kony-2026-07-25T224202.png
security:
- kind: domain-security
  name: Kony Domain Security
  slug: kony-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kony
tags:
- Company
- Low-Code
- Mobile
- Application Development
- Digital Banking
- Enterprise
- Acquired
website: https://www.kony.com/
---
