---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 2 published API entries'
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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://www.a2bio.com/wp-json/
  baseurl_source: declared
  description: Model Context Protocol servers exposed by the WordPress MCP adapter. Both servers require OAuth 2.1 bearer auth (observed HTTP 401 anonymously).
  name: A2 Biotherapeutics MCP API
  slug: a2-biotherapeutics-mcp-api
- description: 'The public WordPress REST API (wp-json) of the A2 Biotherapeutics website at www.a2bio.com: the route index of the site''s content management system, catalogued as one site surface rather than as separ'
  name: A2 Biotherapeutics Website (WordPress REST)
  slug: a2bio-com-website-wordpress-rest
artifact_total: 11
collections:
- collection_type: open
  name: A2 Biotherapeutics WordPress REST MCP API
  slug: open-a2-biotherapeutics-mcp-api
- collection_type: open
  name: API Collection
  slug: open-a2-biotherapeutics-wp-rest-discovery-original
common:
- group: company
  title: ''
  type: Website
  url: https://www.a2bio.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.a2bio.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://www.a2bio.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.a2bio.com/feed/
- group: company
  title: ''
  type: Careers
  url: https://www.a2bio.com/careers/
- group: company
  title: ''
  type: Investors
  url: https://www.a2bio.com/about-us/investors/
- group: operate
  title: ''
  type: Contact
  url: https://www.a2bio.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.a2bio.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.a2bio.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.a2bio.com/california-compliance/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/a2-biotherapeutics_stock/
- group: other
  href: https://artifacts.apis.io/a2-biotherapeutics/overlays/a2-biotherapeutics-wp-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/a2-biotherapeutics-wp-rest-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/a2-biotherapeutics/mcp/a2-biotherapeutics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/a2-biotherapeutics-mcp.yml
- group: build
  href: https://artifacts.apis.io/a2-biotherapeutics/mcp/a2-biotherapeutics-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/a2-biotherapeutics-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/a2-biotherapeutics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/a2-biotherapeutics/llms/a2-biotherapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a2-biotherapeutics-llms.txt
- group: agent
  href: https://artifacts.apis.io/a2-biotherapeutics/well-known/a2-biotherapeutics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/a2-biotherapeutics-well-known.yml
- group: other
  href: https://artifacts.apis.io/a2-biotherapeutics/well-known/a2-biotherapeutics-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/a2-biotherapeutics-robots.txt
- group: auth
  href: https://artifacts.apis.io/a2-biotherapeutics/authentication/a2-biotherapeutics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/a2-biotherapeutics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/a2-biotherapeutics/scopes/a2-biotherapeutics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/a2-biotherapeutics-scopes.yml
- group: design
  href: https://artifacts.apis.io/a2-biotherapeutics/conventions/a2-biotherapeutics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/a2-biotherapeutics-conventions.yml
- group: design
  href: https://artifacts.apis.io/a2-biotherapeutics/errors/a2-biotherapeutics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/a2-biotherapeutics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/a2-biotherapeutics/data-model/a2-biotherapeutics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/a2-biotherapeutics-data-model.yml
- group: design
  href: https://artifacts.apis.io/a2-biotherapeutics/lifecycle/a2-biotherapeutics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/a2-biotherapeutics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/a2-biotherapeutics/conformance/a2-biotherapeutics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/a2-biotherapeutics-conformance.yml
- group: auth
  href: https://artifacts.apis.io/a2-biotherapeutics/security/a2-biotherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a2-biotherapeutics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/a2-biotherapeutics/terms/a2-biotherapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/a2-biotherapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/a2-biotherapeutics/privacy/a2-biotherapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/a2-biotherapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/a2-biotherapeutics/eligibility/a2-biotherapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/a2-biotherapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/a2-biotherapeutics/data-license/a2-biotherapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/a2-biotherapeutics-data-license.yml
created: '2026-08-02'
description: A2 Biotherapeutics (A2 Bio) is a clinical-stage biotechnology company headquartered in Agoura Hills, California, founded in 2018 by Alexander Kamb, Michael Gallo and Paul Kang. It develops logic-gated cell therapies for solid tumors on its proprietary Tmod platform, a two-receptor activator/blocker design that lets an engineered T cell attack tumor cells which have lost an HLA allele while sparing normal cells that retain it. A2 Bio operates no developer API programme and publishes no product, clinical or research API. It is catalogued here because its corporate website runs a live WordPress REST API with 298 discoverable routes, and because that same install exposes two Model Context Protocol servers guarded by an OAuth 2.1 authorization server the host advertises through RFC 8414 and RFC 9728 metadata.
image: https://www.a2bio.com/wp-content/uploads/A2-Bio-Email-Logo-200-x-200.jpg
layout: provider
mcp_servers:
- description: A2 Biotherapeutics' corporate WordPress site exposes two live Model Context Protocol servers under the `mcp` REST namespace, guarded by an OAuth 2.1 authorization server the same host advertises via R
  name: A2 Biotherapeutics MCP Server
  slug: a2-biotherapeutics-mcp-yml
modified: '2026-08-02'
name: A2 Biotherapeutics
nav: Providers
network: true
overview: 'A2 Biotherapeutics is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including MCP API, and 1 more. Tagged areas include Company, Biotechnology, Life Sciences, Cell Therapy, and Immuno-Oncology.


  The A2 Biotherapeutics catalog on APIs.io includes 1 Spectral governance ruleset.


  A2 Biotherapeutics'' developer surface includes engineering blog, authentication, and 28 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: A2 Biotherapeutics API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 6
  slug: a2-biotherapeutics-rules
scopes:
- name: A2 Biotherapeutics Scopes
  scope_count: 1
  slug: a2-biotherapeutics-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 12.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.34
  coverage:
    artifact_dirs: 27
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 20.2
    developer_ergonomics: 25.0
    discoverability: 61.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/a2-biotherapeutics/a2-biotherapeutics-2026-08-07T160729.png
security:
- kind: authentication
  name: A2 Biotherapeutics Authentication
  slug: a2-biotherapeutics-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: A2 Biotherapeutics Domain Security
  slug: a2-biotherapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Discover the A2 Biotherapeutics API and MCP surface
  slug: a2-biotherapeutics-discover-surface
  url: https://artifacts.apis.io/a2-biotherapeutics/skills/a2-biotherapeutics-discover-surface.md
- name: Read the A2 Biotherapeutics newsroom
  slug: a2-biotherapeutics-read-newsroom
  url: https://artifacts.apis.io/a2-biotherapeutics/skills/a2-biotherapeutics-read-newsroom.md
slug: a2-biotherapeutics
tags:
- Company
- Biotechnology
- Life Sciences
- Cell Therapy
- Immuno-Oncology
- Oncology
- Pharmaceuticals
- Clinical Trials
- Healthcare
- MCP
- WordPress
website: https://www.a2bio.com/
---
