---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 8.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A free, read-only Model Context Protocol server that gives AI assistants dyscalculia prevalence figures from population studies, full references with DOI or PMID, the data behind the statistics page c
  name: Dyscalculia.io MCP Server
  slug: dyscalculia-io-mcp-server
- description: 'Sourced dyscalculia statistics as static JSON and CSV files: prevalence studies, comorbidity, persistence, maths anxiety, chart data and references, plus the screening-test item sets and scoring rules'
  name: Dyscalculia.io Statistics Dataset
  slug: dyscalculia-io-statistics-dataset
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/dyscalculia-io/plans/dyscalculia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dyscalculia-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dyscalculia-io/components/dyscalculia-io-components.yml
  title: ''
  type: Components
  url: components/dyscalculia-io-components.yml
- group: operate
  href: https://artifacts.apis.io/dyscalculia-io/changelog/dyscalculia-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dyscalculia-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/dyscalculia-io/conventions/dyscalculia-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dyscalculia-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/dyscalculia-io/lifecycle/dyscalculia-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dyscalculia-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/dyscalculia-io/llms/dyscalculia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dyscalculia-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/dyscalculia-io/mcp/dyscalculia-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dyscalculia-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/dyscalculia-io/hosts/dyscalculia-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dyscalculia-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/dyscalculia-io/vendors/dyscalculia-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dyscalculia-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/dyscalculia-io/packages/dyscalculia-io-packages.yml
  title: ''
  type: SDKs
  url: packages/dyscalculia-io-packages.yml
- group: build
  href: https://artifacts.apis.io/dyscalculia-io/packages/dyscalculia-io-packages.yml
  title: ''
  type: Packages
  url: packages/dyscalculia-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/dyscalculia-io/security/dyscalculia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dyscalculia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dyscalculia.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dyscalculia.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dyscalculia.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dyscalculia.io/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dyscalculia-io
- group: start
  title: ''
  type: Login
  url: https://dyscalculia.io/dashboard?lang=en
- group: commercial
  title: ''
  type: Pricing
  url: https://dyscalculia.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dyscalculia.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dyscalculia.io/terms
- group: operate
  title: ''
  type: ChangeLog
  url: https://dyscalculia.io/changelog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.dyscalculia.io/changelog
- group: operate
  title: ''
  type: FAQ
  url: https://docs.dyscalculia.io/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dyscalculia.io/privacy
created: '2026-12-24'
description: 'Dyscalculia.io is an online dyscalculia program for kids and adults: a free five-game number-sense screening test and short daily practice games in the browser, sold as a monthly or yearly subscription. For developers it publishes free, open-source tools: a read-only hosted MCP server (also installable with npx) that returns cited dyscalculia prevalence figures, references with DOIs, chart data and a description of the screening test; sourced dyscalculia statistics as CSV and JSON under CC BY 4.0; and embeddable number practice games as a script tag, web component or React component.'
image: https://dyscalculia.io/og?title=Dyscalculia.io%3A+Online+Dyscalculia+Program+%26+Free+Test
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dyscalculia.io over streamable HTTP; 6 tools listed.
  name: Dyscalculia.io MCP server
  slug: dyscalculia
modified: '2026-12-25'
name: Dyscalculia.io
nav: Providers
network: true
overview: 'Dyscalculia.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Dyscalculia, Open Data, and MCP.


  Dyscalculia.io''s developer surface includes changelog, documentation, getting-started guide, pricing, FAQ, and 20 more developer resources.'
plans:
- name: Dyscalculia.io Plans Pricing
  plan_count: 3
  slug: dyscalculia-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Dyscalculia.io Rate Limits
  slug: dyscalculia-io-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 18.4
      score: 14.4
      weight: 0.15
    base: 31.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.55
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dyscalculia.io Domain Security
  slug: dyscalculia-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: dyscalculia-research
  slug: dyscalculia-io-dyscalculia-research
  url: https://artifacts.apis.io/dyscalculia-io/skills/dyscalculia-io-dyscalculia-research.md
slug: dyscalculia-io
tags:
- Company
- Education
- Dyscalculia
- Open Data
- MCP
- Learning Disabilities
- Statistics
website: https://dyscalculia.io/
---
