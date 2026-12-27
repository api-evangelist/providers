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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/chamber-cardio/security/chamber-cardio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chamber-cardio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chambercardio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.chambercardio.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chambercardio.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.chambercardio.com
- group: auth
  href: https://artifacts.apis.io/chamber-cardio/security/chamber-cardio-trust-center.yml
  title: Chamber Cardio Trust Center (captured)
  type: TrustCenter
  url: security/chamber-cardio-trust-center.yml
- group: auth
  title: SOC 2 / HIPAA / ONC
  type: Compliance
  url: https://trust.chambercardio.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chamber-cardio
- group: agent
  href: https://artifacts.apis.io/chamber-cardio/llms/chamber-cardio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chamber-cardio-llms.txt
- group: other
  href: https://artifacts.apis.io/chamber-cardio/privacy/chamber-cardio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chamber-cardio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chamber-cardio/compliance/chamber-cardio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chamber-cardio-compliance.yml
created: '2026-07-17'
description: Chamber Cardio is a Washington, D.C.-based healthcare technology company building a cardiology-focused platform for value-based care. Chamber partners with cardiology practices and health plans to align clinical signals, workflows, and patient data so cardiologists can identify high-risk patients earlier, close gaps against treatment guidelines, and reduce administrative burden. Its workflow-integrated AI surfaces clearer signal from the large volumes of cardiovascular data generated in care, supporting better patient outcomes and financial predictability for payers as cardiology moves beyond fee-for-service. The company supports more than 500 cardiologists across seven states and raised a $60M Series A led by Frist Cressey Ventures, with participation from General Catalyst, AlleyCorp, American Family Ventures, Company Ventures, Optum Ventures, Healthworx Ventures, and Black Opal Ventures. Chamber does not currently publish a public developer API or documentation portal; its
  platform is built on a FHIR-based data stack (Medplum) with internal REST and GraphQL services.
image: https://cdn.prod.website-files.com/6994959a93cdeec790c08dc8/69a45bd8f71af4b4a27561db_Chamber-WhereCareComesTogether.jpg
layout: provider
modified: '2026-07-18'
name: Chamber Cardio
nav: Providers
network: true
overview: 'Chamber Cardio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Cardiology, Value-Based Care, and Health Tech.


  Chamber Cardio''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 12.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chamber-cardio/chamber-cardio-2026-07-25T205029.png
security:
- kind: domain-security
  name: Chamber Cardio Domain Security
  slug: chamber-cardio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Chamber Cardio Trust Center
  slug: chamber-cardio-trust-center
  summary_line: SOC 2, HIPAA, ONC
slug: chamber-cardio
tags:
- Company
- Healthcare
- Cardiology
- Value-Based Care
- Health Tech
- FHIR
- Care Coordination
- Payers
website: https://www.chambercardio.com/
---
