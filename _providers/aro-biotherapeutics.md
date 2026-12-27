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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: platform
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A live, anonymously reachable Model Context Protocol endpoint served from Aro Biotherapeutics' own host and advertised in the site's llms.txt. It is provided by the Wix platform, not built by Aro — it
  name: Aro Biotherapeutics Site MCP
  slug: site-mcp
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.arobiotx.com/
- group: agent
  href: https://artifacts.apis.io/aro-biotherapeutics/mcp/aro-biotherapeutics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aro-biotherapeutics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aro-biotherapeutics/llms/aro-biotherapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aro-biotherapeutics-llms.txt
- group: auth
  href: https://artifacts.apis.io/aro-biotherapeutics/authentication/aro-biotherapeutics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aro-biotherapeutics-authentication.yml
- group: design
  href: https://artifacts.apis.io/aro-biotherapeutics/conformance/aro-biotherapeutics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aro-biotherapeutics-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aro-biotherapeutics/security/aro-biotherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aro-biotherapeutics-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.arobiotx.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.arobiotx.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arobiotx.com/legal-notices
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arobiotx.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/aro-biotherapeutics/terms/aro-biotherapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aro-biotherapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aro-biotherapeutics/privacy/aro-biotherapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aro-biotherapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aro-biotherapeutics/eligibility/aro-biotherapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aro-biotherapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aro-biotherapeutics/ai-preferences/aro-biotherapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aro-biotherapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aro-biotherapeutics/data-license/aro-biotherapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aro-biotherapeutics-data-license.yml
created: '2026-08-06'
description: Aro Biotherapeutics is a Philadelphia-based biotechnology company developing tissue-targeted genetic medicines built on Centyrins, a proprietary engineered human protein scaffold that is small, stable and highly soluble. Aro conjugates Centyrins to oligonucleotide payloads (Centyrin-siRNA conjugates) to deliver RNA- and DNA-based therapeutics precisely to cells and tissues outside the liver, including muscle and immune cells. Its lead program, ABX1100, is a CD71-targeted Centyrin-siRNA conjugate for Pompe disease that has received FDA orphan drug designation. The company is privately held, raised a $41.5M Series B led by Cowen Healthcare Investments with participation from Johnson & Johnson Innovation, and is headquartered at 601 Walnut Street, Philadelphia, PA. Aro publishes no developer program, API reference or SDK; the only machine-readable surface on its domain is the Wix-platform llms.txt and Site MCP endpoint.
image: https://static.wixstatic.com/media/55e8e9_a8e1814d42074178825df49af5a75963~mv2.jpg/v1/fill/w_1851,h_930,al_c/55e8e9_a8e1814d42074178825df49af5a75963~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.arobiotx.com over HTTP; 9 tools listed.
  name: ARO Live
  slug: aro-live
modified: '2026-08-06'
name: Aro Biotherapeutics
nav: Providers
network: true
overview: 'Aro Biotherapeutics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Genetic Medicine, and Life Sciences.


  Aro Biotherapeutics'' developer surface includes authentication, engineering blog, support, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    base: 19.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.5
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.5
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aro-biotherapeutics/aro-biotherapeutics-2026-08-07T161732.png
security:
- kind: authentication
  name: Aro Biotherapeutics Authentication
  slug: aro-biotherapeutics-authentication
  summary_line: none/session-token · 2 schemes
- kind: domain-security
  name: Aro Biotherapeutics Domain Security
  slug: aro-biotherapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aro-biotherapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Genetic Medicine
- Life Sciences
- Pharmaceuticals
- MCP
website: https://www.arobiotx.com/
---
