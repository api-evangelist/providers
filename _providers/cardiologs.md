---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://cardiologs.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.philips.co.uk:443/healthcare/ambulatory-monitoring-and-diagnostics/ecg-monitoring/cardiologs-ecg-analysis — a different registrable domain (cardiologs.com -> philips.co.uk), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: Philips
  type: ParentCompany
  url: https://apis.io/providers/philips/
- group: auth
  href: https://artifacts.apis.io/cardiologs/security/cardiologs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardiologs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardiologs.com/
created: '2026-07-17'
description: Cardiologs is a cloud-based ECG analysis platform that uses clinically validated artificial intelligence to streamline cardiac diagnostics, helping clinicians and healthcare providers reduce the burden of manual ECG interpretation while improving diagnostic scalability and accessibility. Founded in Paris in 2014, Cardiologs was acquired by Philips in 2021 and is now offered as part of Philips ambulatory monitoring and diagnostics (ECG monitoring) portfolio. The company publishes no public developer API, SDK, or developer portal; its primary domain redirects to the Philips healthcare product page.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cardiologs.png
layout: provider
modified: '2026-07-18'
name: Cardiologs
nav: Providers
network: true
overview: Cardiologs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, ECG, Cardiac Diagnostics, and Artificial Intelligence.
random_paper: 23
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.38
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cardiologs/cardiologs-2026-07-25T204519.png
security:
- kind: domain-security
  name: Cardiologs Domain Security
  slug: cardiologs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cardiologs
tags:
- Company
- Healthcare
- ECG
- Cardiac Diagnostics
- Artificial Intelligence
- Medical Devices
- Cardiology
- Philips
website: https://cardiologs.com/
---
