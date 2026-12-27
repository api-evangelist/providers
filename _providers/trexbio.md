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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/trexbio/mcp/trexbio-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/trexbio-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trexbio/mcp/trexbio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trexbio-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://trex.bio/
- group: company
  title: ''
  type: About
  url: https://trex.bio/about-trex-bio/
- group: other
  title: ''
  type: Platform
  url: https://trex.bio/deep-biology-platform/
- group: other
  title: ''
  type: Pipeline
  url: https://trex.bio/pipeline/
- group: company
  title: ''
  type: Blog
  url: https://trex.bio/news/
- group: company
  title: ''
  type: BlogFeeds
  url: https://trex.bio/feed/
- group: other
  title: ''
  type: Research
  url: https://trex.bio/news/
- group: company
  title: ''
  type: Careers
  url: https://trex.bio/careers/
- group: operate
  title: ''
  type: Contact
  url: https://trex.bio/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trex.bio/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trex.bio/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://trex.bio/cookie-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trexbio-inc/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trexbio
- group: company
  title: ''
  type: Investors
  url: https://forgeglobal.com/trexbio_stock/
- group: agent
  href: https://artifacts.apis.io/trexbio/llms/trexbio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trexbio-llms.txt
- group: agent
  href: https://artifacts.apis.io/trexbio/well-known/trexbio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trexbio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/trexbio/security/trexbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trexbio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/trexbio/terms/trexbio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trexbio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trexbio/privacy/trexbio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trexbio-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/trexbio/data-license/trexbio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trexbio-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: 'TRexBio is a clinical-stage Treg biologics company with no developer program at all — trex.bio is a WordPress/WP Engine marketing site, and the only machine-readable things on it are stock CMS plumbing: the WordPress core REST API at /wp-json/ (342 routes, all of them WordPress and plugin routes), a Yoast-SEO-generated /llms.txt listing news posts and careers pages, and an undocumented WordPress MCP adapter at /wp-json/mcp/mcp-oauth-server that returns 401 mcp_unauthorized to anonymous tools/list — there is no product API, no /openapi.json, no docs host, and github.com/trexbio has zero public repositories.'
  evidence:
  - status: 404
    url: https://trex.bio/openapi.json
  - status: 404
    url: https://trex.bio/graphql
  - status: 404
    url: https://trex.bio/.well-known/agent-card.json
  - status: 401
    url: https://trex.bio/wp-json/mcp/mcp-oauth-server
  - status: 200
    url: https://trex.bio/llms.txt
  - status: 200
    url: https://api.github.com/orgs/trexbio/repos
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: TRexBio, Inc. is a clinical-stage biotechnology company headquartered at 681 Gateway Blvd in South San Francisco, California, founded in 2018 and seed funded by SV Health Investors, that discovers and develops immunoregulatory biologics based on tissue regulatory T cell (Treg) biology. Its Deep Biology Platform combines human tissue samples, computational biology and immunobiology expertise to map how tissue Tregs behave in disease and to identify and characterize novel targets for inflammatory, autoimmune and other immune-mediated conditions. Disclosed programs include TRB-061, the CD30 agonist TRB-071, TRB-081, and the Lilly-partnered TRB-051, with Phase 1 trials expected to initiate in 2027. The company announced an $84 million Series B in November 2024 and closed a further $50 million financing in January 2026; investors include Eli Lilly and Company, Pfizer Ventures, Johnson & Johnson, SV Health Investors and Polaris Partners. TRexBio publishes no developer program, API
  documentation, SDK or machine-readable API contract. trex.bio is a WordPress marketing site whose only machine-readable surfaces are the WordPress core REST API, a Yoast-generated llms.txt, and an OAuth-protected WordPress MCP adapter endpoint — CMS infrastructure rather than a product API.
image: https://trex.bio/wp-content/uploads/2025/10/cropped-Group-3.png
layout: provider
mcp_servers:
- description: Remote MCP server at trex.bio over HTTP.
  name: TRexBio MCP Server
  slug: trexbio-wordpress-mcp
modified: '2026-08-05'
name: TRexBio
nav: Providers
network: true
overview: 'TRexBio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Pharmaceuticals, and Immunology.


  TRexBio''s developer surface includes engineering blog and 22 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.81
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 11.8
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trexbio/trexbio-2026-09-02T164219.png
security:
- kind: domain-security
  name: TRexBio Domain Security
  slug: trexbio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trexbio
tags:
- Company
- Biotechnology
- Life Sciences
- Pharmaceuticals
- Immunology
- Drug Discovery
- Regulatory T Cells
- Clinical Stage
- Computational Biology
- Therapeutics
- South San Francisco
website: https://trex.bio/
---
