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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: three_quarters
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
  score: 16.2
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'Check who is behind a UK company: Companies House profiles, officers, persons with significant control, charges and filings, Charity Commission records, disqualified directors, HM Land Registry title '
  name: UK Due Diligence MCP
  slug: uk-due-diligence-mcp
- description: Value or appraise a UK property with HM Land Registry price paid data, comparable sales, EPC certificates, live property listings, rental analysis, gross yield and stamp duty calculation.
  name: UK Property Data MCP
  slug: property-shared
- description: Search UK legislation, court judgments from Find Case Law, Hansard debates, bills, divisions, committees and HMRC guidance and manuals, with citation parsing and OSCOLA formatting.
  name: UK Legal Research MCP
  slug: uk-legal-mcp
- description: Find open tenders and past awards from Find a Tender and Contracts Finder, and profile what each public buyer has bought and from which suppliers.
  name: UK Procurement MCP
  slug: uk-procurement-mcp
- description: Search and read GOV.UK guidance pages section by section, list and profile government organisations, and look up the local authority, region and constituency for a UK postcode.
  name: GOV.UK MCP
  slug: govuk-mcp
- description: Pine Script v6 documentation lookup, section search and function validation for AI code generation of TradingView indicators and strategies.
  name: Pine Script v6 Documentation MCP
  slug: pinescript-mcp
artifact_total: 16
common:
- group: build
  href: https://artifacts.apis.io/bouch-dev/cli/bouch-dev-cli.yml
  title: ''
  type: CLI
  url: cli/bouch-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/bouch-dev/changelog/bouch-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bouch-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/bouch-dev/conventions/bouch-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bouch-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bouch-dev/authentication/bouch-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bouch-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/bouch-dev/lifecycle/bouch-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bouch-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bouch-dev/conformance/bouch-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bouch-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/bouch-dev/hosts/bouch-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bouch-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/bouch-dev/integrations/bouch-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bouch-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bouch-dev/vendors/bouch-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bouch-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/bouch-dev/packages/bouch-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/bouch-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/bouch-dev/packages/bouch-dev-packages.yml
  title: ''
  type: Packages
  url: packages/bouch-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/bouch-dev/security/bouch-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bouch-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bouch.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paulieb89
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bouch.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://github.com/paulieb89/bouch-registry/issues
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.bouch.dev/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.bouch.dev/#how
created: '2026-12-24'
description: 'BOUCH (BOUCH AI LTD, registered in England and Wales, company 17593064) builds open-source Model Context Protocol servers that put UK public data straight into AI agents: Companies House, Charity Commission, HM Land Registry, The Gazette and sanctions-list due diligence; property comparables, EPC, listings, rental yield and stamp duty; UK legislation, case law, Hansard and HMRC guidance; Find a Tender and Contracts Finder procurement; and GOV.UK content and postcode lookup. Each server is hosted on Fly.io over Streamable HTTP with no API key, and most are MIT licensed and published to PyPI. BOUCH also publishes a Pine Script v6 documentation MCP server (listed in the MCP Registry as "Pine Script v6 Documentation") for TradingView script generation.'
image: https://www.bouch.dev/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at uk-due-diligence-mcp.fly.dev; 18 tools listed.
  name: BOUCH Due diligence MCP server
  slug: uk-due-diligence-mcp
- description: Remote MCP server at property-shared.fly.dev; 26 tools listed.
  name: BOUCH Property MCP server
  slug: property-app
- description: Remote MCP server at uk-legal-mcp.fly.dev; 36 tools listed.
  name: BOUCH Legal and tax MCP server
  slug: uk-legal-mcp
- description: Remote MCP server at uk-procurement-mcp.fly.dev; 8 tools listed.
  name: BOUCH Procurement MCP server
  slug: uk-procurement-mcp
- description: Remote MCP server at govuk-mcp.fly.dev; 7 tools listed.
  name: BOUCH GOV.UK MCP server
  slug: govuk-mcp
- description: Remote MCP server at pinescript-mcp.fly.dev; 12 tools listed.
  name: BOUCH Pine Script v6 Documentation MCP server
  slug: pinescript-docs
modified: '2026-12-24'
name: BOUCH
nav: Providers
network: true
overview: 'BOUCH is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, UK Public Data, Due Diligence, and Property.


  BOUCH''s developer surface includes CLI, changelog, authentication, support, documentation, and 13 more developer resources.'
plans:
- name: BOUCH Plans Pricing
  plan_count: 0
  slug: bouch-dev-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: BOUCH Rate Limits
  slug: bouch-dev-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    base: 22.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.04
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.3
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BOUCH Authentication
  slug: bouch-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BOUCH Domain Security
  slug: bouch-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bouch-dev
tags:
- Company
- MCP
- UK Public Data
- Due Diligence
- Property
- Legal
- Procurement
- Government
- Open Source
- AI Agents
website: https://bouch.dev/
---
