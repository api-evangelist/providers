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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://sablebio.com/
- group: other
  title: ''
  type: Product
  url: https://sablebio.com/product
- group: company
  title: ''
  type: Blog
  url: https://sablebio.com/news
- group: start
  title: ''
  type: SignUp
  url: https://sablebio.com/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sablebio.com/documents/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sablebio.com/documents/privacy-policy
- group: auth
  href: https://artifacts.apis.io/sable-bio/security/sable-bio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sable-bio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sable-bio/security/sable-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sable-bio-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sable-bio
- group: commercial
  href: https://artifacts.apis.io/sable-bio/terms/sable-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sable-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sable-bio/privacy/sable-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sable-bio-privacy-policy.yml
created: '2026-07-17'
description: Sable Bio is a London-based drug-safety intelligence company building an AI-augmented platform, Sable Target Intelligence, that helps toxicologists, informaticians, and drug discovery scientists assess and mitigate target safety risk earlier in the drug development process. The platform aggregates and quantifies clinical, genetic, experimental, and literature evidence into a unified Target Safety Intelligence surface so safety teams can systematically prioritize and de-risk drug targets faster than traditional manual review. The company is headquartered in East London (Runway East Aldgate) and is backed by Episode One, Seedcamp, and MMC Ventures. Sable Bio was added to the API Evangelist network as a portfolio lead; as of this enrichment pass it operates a public marketing and product site with a Vanta-hosted trust center but does not yet publish a developer-facing API, documentation, or data-access surface.
image: https://framerusercontent.com/assets/rtayjHLkJ6lU9Q3Qa3AAkKoNdDk.png
layout: provider
modified: '2026-07-21'
name: Sable Bio
nav: Providers
network: true
overview: 'Sable Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drug Safety, Toxicology, Life Sciences, and Biotechnology.


  Sable Bio''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.86
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sable-bio/sable-bio-2026-09-02T154239.png
security:
- kind: domain-security
  name: Sable Bio Domain Security
  slug: sable-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Sable Bio Trust Center
  slug: sable-bio-trust-center
  summary_line: trust center published
slug: sable-bio
tags:
- Company
- Drug Safety
- Toxicology
- Life Sciences
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Artificial Intelligence
- Data Intelligence
website: https://sablebio.com/
---
