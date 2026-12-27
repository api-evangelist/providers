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
  href: https://artifacts.apis.io/caribou-biosciences/hosts/caribou-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caribou-biosciences-hosts.yml
- group: build
  href: https://artifacts.apis.io/caribou-biosciences/packages/caribou-biosciences-packages.yml
  title: ''
  type: SDKs
  url: packages/caribou-biosciences-packages.yml
- group: build
  href: https://artifacts.apis.io/caribou-biosciences/packages/caribou-biosciences-packages.yml
  title: ''
  type: Packages
  url: packages/caribou-biosciences-packages.yml
- group: auth
  href: https://artifacts.apis.io/caribou-biosciences/security/caribou-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caribou-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cariboubio.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cariboubio.com/technology/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cariboubio.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cariboubio.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/caribou-biosciences/terms/caribou-biosciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caribou-biosciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caribou-biosciences/privacy/caribou-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caribou-biosciences-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/caribou-biosciences/ai-preferences/caribou-biosciences-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caribou-biosciences-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/caribou-biosciences/data-license/caribou-biosciences-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/caribou-biosciences-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found at the API host https://api.cariboubio.com
  evidence:
  - status: 0
    url: https://api.cariboubio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Caribou Biosciences is a clinical-stage biopharmaceutical company focused on developing transformative genome‑edited allogeneic cell therapies. Leveraging its proprietary CRISPR hybrid RNA‑DNA (chRDNA) technology, Caribou creates off‑the‑shelf CAR‑T cell therapies aimed at treating devastating diseases such as cancers and genetic disorders. The company emphasizes precision genome editing, armored cell therapies, and rapid patient access, positioning itself as a leader in the CRISPR field.
layout: provider
modified: '2026-10-07'
name: Caribou Biosciences
nav: Providers
network: true
overview: 'Caribou Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Genome Editing, Cell Therapy, and CRISPR.


  Caribou Biosciences'' developer surface includes documentation and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.2
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caribou-biosciences/caribou-biosciences-2026-11-03T123349.png
security:
- kind: domain-security
  name: Caribou Biosciences Domain Security
  slug: caribou-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: caribou-biosciences
tags:
- Company
- Biotechnology
- Genome Editing
- Cell Therapy
- CRISPR
website: https://www.cariboubio.com
---
