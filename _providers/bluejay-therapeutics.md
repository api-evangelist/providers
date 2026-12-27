---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 10.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The public WordPress REST API (wp-json) of the Bluejay Therapeutics website at bluejaytx.com: the route index of the site''s content management system, catalogued as one site surface rather than as sep'
  name: Bluejay Therapeutics Website (WordPress REST)
  slug: bluejaytx-com-website-wordpress-rest
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/bluejay-therapeutics/capabilities/bluejay-therapeutics-capability-edges.yml
  title: Bluejay Therapeutics Business Capability Map
  type: CapabilityMap
  url: capabilities/bluejay-therapeutics-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bluejay-therapeutics/overlays/bluejay-therapeutics-content-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bluejay-therapeutics-content-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://bluejaytx.com/
- group: company
  title: ''
  type: Blog
  url: https://bluejaytx.com/category/press-releases/
- group: company
  title: ''
  type: BlogRSS
  url: https://bluejaytx.com/feed/
- group: other
  title: ''
  type: Publications
  url: https://bluejaytx.com/category/publication/
- group: other
  title: ''
  type: Sitemap
  url: https://bluejaytx.com/sitemap.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bluejay-therapeutics/
- group: other
  title: ''
  type: Acquirer
  url: https://mirumpharma.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/bluejay-therapeutics_stock/
- group: auth
  href: https://artifacts.apis.io/bluejay-therapeutics/authentication/bluejay-therapeutics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bluejay-therapeutics-authentication.yml
- group: design
  href: https://artifacts.apis.io/bluejay-therapeutics/conventions/bluejay-therapeutics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bluejay-therapeutics-conventions.yml
- group: design
  href: https://artifacts.apis.io/bluejay-therapeutics/conformance/bluejay-therapeutics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bluejay-therapeutics-conformance.yml
- group: design
  href: https://artifacts.apis.io/bluejay-therapeutics/errors/bluejay-therapeutics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bluejay-therapeutics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bluejay-therapeutics/lifecycle/bluejay-therapeutics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bluejay-therapeutics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bluejay-therapeutics/data-model/bluejay-therapeutics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bluejay-therapeutics-data-model.yml
- group: design
  href: https://artifacts.apis.io/bluejay-therapeutics/json-ld/bluejay-therapeutics-json-ld.yml
  title: ''
  type: JSONLD
  url: json-ld/bluejay-therapeutics-json-ld.yml
- group: agent
  href: https://artifacts.apis.io/bluejay-therapeutics/well-known/bluejay-therapeutics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluejay-therapeutics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bluejay-therapeutics/security/bluejay-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluejay-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bluejay-therapeutics/llms/bluejay-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluejay-therapeutics-llms.txt
- group: agent
  href: https://artifacts.apis.io/bluejay-therapeutics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-08-07'
description: 'Bluejay Therapeutics, Inc. was a clinical-stage biopharmaceutical company headquartered in Redwood City, California, developing treatments for viral hepatitis and liver disease. Its lead asset, brelovitug (BJT-778), is an investigational monoclonal antibody targeting the surface antigen shared by the hepatitis D and hepatitis B viruses; it received U.S. FDA Breakthrough Therapy designation for chronic hepatitis delta and reported a 100% virologic response at week 48 in its Phase 2 monotherapy study before entering the AZURE-2 global Phase 3 trial. The company also advanced a proprietary TLR9 agonist (cavrotolimod), a liver-targeted HBV transcript inhibitor (BJT-628) and a liver-targeted fatty acid synthase inhibitor (BJT-188) toward a combination regimen aimed at functional cure of chronic hepatitis B. Mirum Pharmaceuticals agreed to acquire Bluejay Therapeutics in December 2025 and completed the acquisition on 26 January 2026; the corporate site now serves a single acquisition
  notice redirecting readers to mirumpharma.com. Bluejay Therapeutics never ran a developer program — no product API, no developer portal, no API documentation, no SDKs, no GitHub organisation and no package-registry presence. The only machine-readable surface reachable without credentials is the WordPress REST content API behind bluejaytx.com, catalogued here. That surface is notable for outliving the web site it belongs to: the marketing page tree was deleted in the teardown, but the REST API and the post archive still serve all 35 press releases and publication notices from 2021 through 2025 with full text.'
image: https://bluejaytx.com/wp-content/uploads/2023/01/BluejayTx_Logo.png
jsonld:
- class_count: 0
  name: Bluejay Therapeutics Organization Context
  property_count: 0
  slug: bluejay-therapeutics-organization
layout: provider
modified: '2026-08-07'
name: Bluejay Therapeutics
nav: Providers
network: true
overview: 'Bluejay Therapeutics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Pharmaceuticals, Life Sciences, and Hepatology.


  The Bluejay Therapeutics catalog on APIs.io includes 1 JSON-LD context.


  Bluejay Therapeutics'' developer surface includes engineering blog, authentication, and 19 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 12.1
      score: 10.0
      weight: 0.15
    base: 13.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.19
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 9.9
    developer_ergonomics: 20.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluejay-therapeutics/bluejay-therapeutics-2026-08-07T162648.png
security:
- kind: authentication
  name: Bluejay Therapeutics Authentication
  slug: bluejay-therapeutics-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bluejay Therapeutics Domain Security
  slug: bluejay-therapeutics-domain-security
  summary_line: DNSSEC
skill_count: 2
skills:
- name: Harvest the Bluejay Therapeutics media library
  slug: bluejay-therapeutics-harvest-media-library
  url: https://artifacts.apis.io/bluejay-therapeutics/skills/bluejay-therapeutics-harvest-media-library.md
- name: Read the Bluejay Therapeutics press and publication archive
  slug: bluejay-therapeutics-read-press-archive
  url: https://artifacts.apis.io/bluejay-therapeutics/skills/bluejay-therapeutics-read-press-archive.md
slug: bluejay-therapeutics
tags:
- Company
- Biopharmaceutical
- Pharmaceuticals
- Life Sciences
- Hepatology
- Infectious Disease
- Clinical Trials
- Drug Development
- Monoclonal Antibodies
- Content API
website: https://bluejaytx.com/
---
