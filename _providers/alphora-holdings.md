---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://alphoraholdings.com'', ''status'': 302, ''note'': ''declared website redirects to https://alphora-it.com/ — a different registrable domain (alphoraholdings.com -> alphora-it.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  type: Blog
  url: https://alphora-it.com/blog/
- group: auth
  href: https://artifacts.apis.io/alphora-holdings/security/alphora-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphora-holdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alphoraholdings.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alphora-it.com/privacy
- group: other
  href: https://artifacts.apis.io/alphora-holdings/privacy/alphora-holdings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alphora-holdings-privacy-policy.yml
created: '2026-07-17'
description: Alphora (Alphora GmbH / Alphora Holdings) is a Berlin-based, AI-native managed IT services company founded in 2025 and backed by Northzone at the seed stage. Its agentic platform runs IT operations end-to-end for businesses and managed service providers (MSPs) — an integrated IT service desk, managed compliance and documentation, managed AI delivered by forward-deployed engineers, endpoint cybersecurity, user and hardware provisioning, and 24/7 network and cloud monitoring — pairing centralized intelligence with local execution across a shared data lake. The company operates alphora-it.com with a marketing site and active careers portal but does not yet expose a public API, developer portal, SDKs, or machine-readable API specifications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alphora-holdings.png
layout: provider
modified: '2026-10-06'
name: Alphora Holdings
nav: Providers
network: true
overview: 'Alphora Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Artificial Intelligence, Managed IT Services, and IT Operations.


  Alphora Holdings'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.34
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alphora-holdings/alphora-holdings-2026-08-07T174218.png
security:
- kind: domain-security
  name: Alphora Holdings Domain Security
  slug: alphora-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alphora-holdings
tags:
- Company
- Enterprise
- Artificial Intelligence
- Managed IT Services
- IT Operations
- Cybersecurity
- Compliance
- Managed Service Providers
- Germany
website: https://alphoraholdings.com
---
