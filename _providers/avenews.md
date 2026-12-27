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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Avenews does not publish a developer API or machine‑readable contract; the site provides credit services via a web UI only.
  name: Avenews API
  slug: avenews-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/avenews/well-known/avenews-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avenews-well-known.yml
- group: other
  href: https://artifacts.apis.io/avenews/hosts/avenews-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/avenews-hosts.yml
- group: other
  href: https://artifacts.apis.io/avenews/vendors/avenews-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/avenews-vendors.yml
- group: start
  href: https://www.avenews-gt.com/help-categories/getting-started
  title: ''
  type: GettingStarted
  url: https://www.avenews-gt.com/help-categories/getting-started?utm_source=wix
- group: company
  title: ''
  type: BlogRSS
  url: https://www.avenews-gt.com/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.avenews-gt.com/
- group: agent
  href: https://artifacts.apis.io/avenews/mcp/avenews-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/avenews-mcp.yml
- group: agent
  href: https://artifacts.apis.io/avenews/llms/avenews-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avenews-llms.txt
- group: auth
  href: https://artifacts.apis.io/avenews/security/avenews-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avenews-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.avenews-gt.com/avenews-blog
- group: start
  title: ''
  type: SignUp
  url: https://platform.avenews.io/qualification
- group: operate
  title: ''
  type: Support
  url: https://www.avenews-gt.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avenews-gt.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.google.com/document/d/1MkogMc1CDYLaTY0g9qo0kKIF-yIezkTHJs6HcKWmeM8
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avenews-gt
- group: commercial
  href: https://artifacts.apis.io/avenews/terms/avenews-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avenews-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avenews/eligibility/avenews-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avenews-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/avenews/ai-preferences/avenews-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/avenews-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/avenews/data-license/avenews-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avenews-data-license.yml
created: '2026-07-17'
description: Avenews (Avenews-GT) is a Nairobi-based agri-fintech and Digital Credit Provider licensed by the Central Bank of Kenya that delivers transaction-backed, recurring working-capital financing to agricultural SMEs across Kenya. Rather than requiring traditional collateral, Avenews underwrites using digital trade data, M-Pesa and bank statements, and supply-chain history. Its products include the Agri Credit Line (recurring capital to restock inputs), Agri Supplier Financing (invoice financing), Agri Buyer Financing (deferred-payment terms), and Stockist Financing (direct distributor payments). The public site is built on Wix and exposes a Wix Site MCP endpoint plus an llms.txt file for agentic AI access, though Avenews does not publish a bespoke developer API, OpenAPI definition, or developer portal. This profile was surfaced as a Techstars-connected portfolio lead and enriched by the API Evangelist pipeline.
image: https://static.wixstatic.com/media/f44d80_c9ff400ffa4a4561a0195f1d0a468166~mv2.jpg/v1/fill/w_1200,h_630,al_c/f44d80_c9ff400ffa4a4561a0195f1d0a468166~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.avenews-gt.com over HTTP; 7 tools listed.
  name: Avenews MCP Server
  slug: avenews-gt-site
modified: '2026-10-06'
name: Avenews
nav: Providers
network: true
overview: 'Avenews is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Agriculture, Lending, and Working Capital.


  Avenews'' developer surface includes getting-started guide, engineering blog, signup flow, support, and 15 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 16.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.95
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 16.9
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avenews/avenews-2026-07-25T201920.png
security:
- kind: domain-security
  name: Avenews Domain Security
  slug: avenews-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: avenews
tags:
- Company
- Fintech
- Agriculture
- Lending
- Working Capital
- Digital Credit
- Kenya
- Africa
- Supply Chain Finance
website: https://www.avenews-gt.com/
---
