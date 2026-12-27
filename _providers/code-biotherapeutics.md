---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Model Context Protocol server that Code Biotherapeutics' corporate website exposes at https://www.codebiotx.com/_api/mcp. It is the Wix platform site MCP server, served from the company's own host
  name: Code Bio Site MCP Server
  slug: code-bio-site-mcp-server
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/code-biotherapeutics/security/code-biotherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/code-biotherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codebiotx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.codebiotx.com/overview
- group: company
  title: ''
  type: Blog
  url: https://www.codebiotx.com/latest-news
- group: operate
  title: ''
  type: Support
  url: https://www.codebiotx.com/general-inquiries
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.codebiotx.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codebiotx.com/privacy
- group: agent
  href: https://artifacts.apis.io/code-biotherapeutics/llms/code-biotherapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/code-biotherapeutics-llms.txt
- group: agent
  href: https://artifacts.apis.io/code-biotherapeutics/mcp/code-biotherapeutics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/code-biotherapeutics-mcp.yml
- group: auth
  href: https://artifacts.apis.io/code-biotherapeutics/authentication/code-biotherapeutics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/code-biotherapeutics-authentication.yml
- group: design
  href: https://artifacts.apis.io/code-biotherapeutics/conformance/code-biotherapeutics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/code-biotherapeutics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/code-biotherapeutics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/code-biotherapeutics
- group: company
  title: ''
  type: Twitter
  url: https://x.com/codebiotx
- group: commercial
  href: https://artifacts.apis.io/code-biotherapeutics/terms/code-biotherapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/code-biotherapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/code-biotherapeutics/privacy/code-biotherapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/code-biotherapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/code-biotherapeutics/eligibility/code-biotherapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/code-biotherapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/code-biotherapeutics/data-license/code-biotherapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/code-biotherapeutics-data-license.yml
created: '2026-08-09'
description: Code Biotherapeutics (Code Bio) is a privately held genetic medicine company headquartered in Hatfield, Pennsylvania, developing targeted non-viral gene therapies for serious and life-threatening genetic diseases. Its proprietary 3DNA multivalent synthetic DNA delivery platform is engineered to address the dose-related toxicity, off-target effects, immunogenicity, cargo-size limits, bioavailability, re-dosing and manufacturing complexity that constrain viral vectors. The company advances an internal pipeline led by Duchenne Muscular Dystrophy and Type 1 Diabetes programs, with additional targeting research in lung, pancreas and liver, alongside partnership programs including a collaboration with Takeda. Code Bio is not a software vendor and publishes no developer program or REST/GraphQL API; its only machine-readable agent surface is the Wix-platform Model Context Protocol server and llms.txt served from its own corporate website host.
image: https://static.wixstatic.com/media/9d709e_2d584e2635c94c1ca0de7d62d7cda343~mv2.jpg/v1/fill/w_960,h_504,al_c/9d709e_2d584e2635c94c1ca0de7d62d7cda343~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server over streamable HTTP; 9 tools listed.
  name: Code Bio Site MCP Server
  slug: code-bio-site-mcp-server
modified: '2026-08-09'
name: Code Biotherapeutics
nav: Providers
network: true
overview: 'Code Biotherapeutics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Genetic Medicine, Gene Therapy, and Life Sciences.


  Code Biotherapeutics'' developer surface includes documentation, engineering blog, support, authentication, and 14 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    base: 21.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.97
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.0
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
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
screenshot: https://apis.io/screenshots/code-biotherapeutics/code-biotherapeutics-2026-09-02T145118.png
security:
- kind: authentication
  name: Code Biotherapeutics Authentication
  slug: code-biotherapeutics-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Code Biotherapeutics Domain Security
  slug: code-biotherapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: code-biotherapeutics-site-lookup
  slug: code-biotherapeutics-site-lookup
  url: https://artifacts.apis.io/code-biotherapeutics/skills/code-biotherapeutics-site-lookup.md
slug: code-biotherapeutics
tags:
- Company
- Biotechnology
- Genetic Medicine
- Gene Therapy
- Life Sciences
- Pharmaceuticals
- Rare Disease
- Drug Discovery
website: https://www.codebiotx.com/
---
