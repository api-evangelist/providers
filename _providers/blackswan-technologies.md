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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: BlackSwan Technologies (corporate site — domain lapsed, does not resolve)
  type: Website
  url: https://www.blackswantechnologies.ai/
- group: company
  title: BlackSwan Technologies on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/blackswantechnologies
- group: company
  title: BlackSwan Technologies on Crunchbase
  type: Crunchbase
  url: https://www.crunchbase.com/organization/blackswan-technologies
- group: build
  title: BST LABS (BlackSwan Technologies software engineering unit)
  type: GitHubOrganization
  url: https://github.com/BstLabs
- group: other
  title: BST LABS open source repositories
  type: OpenSource
  url: https://github.com/orgs/BstLabs/repositories
- group: docs
  title: DynaCLI documentation (BST LABS)
  type: Documentation
  url: https://bstlabs.github.io/py-dynacli/
- group: build
  href: https://artifacts.apis.io/blackswan-technologies/packages/blackswan-technologies-packages.yml
  title: Published packages
  type: Packages
  url: packages/blackswan-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/blackswan-technologies/cli/blackswan-technologies-cli.yml
  title: Command line tools
  type: CLI
  url: cli/blackswan-technologies-cli.yml
- group: operate
  href: https://artifacts.apis.io/blackswan-technologies/changelog/blackswan-technologies-changelog.yml
  title: Open source release changelog
  type: ChangeLog
  url: changelog/blackswan-technologies-changelog.yml
- group: agent
  href: https://artifacts.apis.io/blackswan-technologies/llms/blackswan-technologies-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/blackswan-technologies-llms.txt
- group: auth
  href: https://artifacts.apis.io/blackswan-technologies/security/blackswan-technologies-domain-security.yml
  title: Domain security probe
  type: DomainSecurity
  url: security/blackswan-technologies-domain-security.yml
created: '2026-08-02'
description: 'BlackSwan Technologies is an enterprise AI software company founded in 2014 by Michael and Elinoar Ouliel, headquartered in London with engineering across Israel, Poland and India. Its flagship product, ELEMENT, is marketed as an Enterprise AI Operating System: a low/no-code platform-as-a-service combining a data fabric, knowledge graphs, machine learning and composite AI so banks and other regulated enterprises can assemble applications for KYC on demand, enhanced due diligence, financial crime, transaction intelligence, market intelligence and underwriting without first consolidating their data. Its software engineering unit, BST LABS, built and open-sourced CAIOS (Cloud AI Operating System) and a family of Python developer tools (DynaCLI, CLVM, PyJdict, PyComposite, AuthK). BlackSwan Technologies was acquired by HUB Cyber Security Ltd. (NASDAQ: HUBC) in a stock-for-stock transaction that closed on 27 January 2025, and its corporate domain blackswantechnologies.ai no longer
  resolves in DNS; the secured data fabric technology is now marketed under HUB Technologies. No public API, developer portal, or machine-readable API contract (OpenAPI, GraphQL, AsyncAPI, MCP, A2A) was found for BlackSwan Technologies during enrichment.'
image: https://web.archive.org/web/20201023224149if_/https://blackswantechnologies.ai/wp-content/uploads/2018/11/cropped-logo_small.png
layout: provider
modified: '2026-08-02'
name: BlackSwan Technologies
nav: Providers
network: true
overview: 'BlackSwan Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Fabric, Knowledge Graph, and Enterprise Software.


  BlackSwan Technologies'' developer surface includes documentation, CLI, changelog, and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 11.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BlackSwan Technologies Domain Security
  slug: blackswan-technologies-domain-security
  summary_line: TLSv1.3
slug: blackswan-technologies
tags:
- Company
- Artificial Intelligence
- Data Fabric
- Knowledge Graph
- Enterprise Software
- Financial Crime
- KYC
- Compliance
- Open Source
- Acquired
website: https://www.blackswantechnologies.ai/
---
