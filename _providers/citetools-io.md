---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A remote, no-key MCP server over Streamable HTTP that lets an AI assistant format a source in a citation style, check references against Crossref, PubMed, DataCite, DBLP and OpenAlex, and find the reg
  name: CiteTools MCP Server
  slug: citetools-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/citetools-io/rate-limits/citetools-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/citetools-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/citetools-io/plans/citetools-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citetools-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/citetools-io/conventions/citetools-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/citetools-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/citetools-io/authentication/citetools-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citetools-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/citetools-io/conformance/citetools-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citetools-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citetools-io/llms/citetools-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citetools-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/citetools-io/mcp/citetools-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/citetools-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/citetools-io/hosts/citetools-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/citetools-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/citetools-io/integrations/citetools-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/citetools-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/citetools-io/vendors/citetools-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/citetools-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/citetools-io/packages/citetools-io-packages.yml
  title: ''
  type: SDKs
  url: packages/citetools-io-packages.yml
- group: build
  href: https://artifacts.apis.io/citetools-io/packages/citetools-io-packages.yml
  title: ''
  type: Packages
  url: packages/citetools-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://citetools.io/blog/getting-started-with-apa-citations
- group: auth
  href: https://artifacts.apis.io/citetools-io/security/citetools-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citetools-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citetools.io/
- group: docs
  title: ''
  type: Documentation
  url: https://citetools.io/tools/mcp
- group: company
  title: ''
  type: Blog
  url: https://citetools.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citetools.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citetools.io/terms
- group: operate
  title: ''
  type: Support
  url: https://citetools.io/contact
- group: company
  title: ''
  type: About
  url: https://citetools.io/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetCopy
created: '2026-12-24'
description: CiteTools is a free citation generator and reference checker made by the team behind GetCopy. It formats a DOI, ISBN, PubMed ID, arXiv ID, web address, BibTeX/RIS entry or pasted reference in APA, MLA, Chicago, Harvard, IEEE, Vancouver, AMA and other styles, and checks reference lists against Crossref, PubMed, DataCite, DBLP and OpenAlex to flag AI-hallucinated and retracted citations. It exposes these tools to AI assistants through a free, no-key remote MCP server.
image: https://citetools.io/_og/d/c_Page,kicker_Free+Citation+Converter,title_Convert+Any+Reference+Into+a+Perfect+Citation,description_~UGFzdGUgYSBET0ksIFVSTCwgSVNCTiwgb3IgbWVzc3kgcmVmZXJlbmNlIOKAkyBnZXQgQVBBLCBNTEEsIENoaWNhZ28sIEhhcnZhcmQsIElFRUUsIFZhbmNvdXZlciwgQU1BLCBBQ1MsIGFuZCBtb3JlIGluIHNlY29uZHMuIE5vIHNpZ24tdXAu,s_cvkvzITNPOwJsSLd.png
layout: provider
mcp_servers:
- description: Remote MCP server at citetools.io over streamable HTTP; 3 tools listed.
  name: CiteTools MCP Server
  slug: citetools
modified: '2026-12-24'
name: CiteTools
nav: Providers
network: true
overview: 'CiteTools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Citations, Academic Writing, Reference Checking, DOI, and MCP.


  CiteTools'' developer surface includes authentication, getting-started guide, documentation, engineering blog, support, and 17 more developer resources.'
plans:
- name: CiteTools Plans Pricing
  plan_count: 1
  slug: citetools-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: CiteTools Rate Limits
  slug: citetools-io-rate-limits
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    base: 28.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.09
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CiteTools Authentication
  slug: citetools-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CiteTools Domain Security
  slug: citetools-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: citetools-io
tags:
- Citations
- Academic Writing
- Reference Checking
- DOI
- MCP
- Research
- Bibliography
website: https://citetools.io/
---
