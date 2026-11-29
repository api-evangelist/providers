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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Holded Agentic Access
  operation_count: 42
  slug: holded-agentic-access
  summary_line: 42 operations · 20 acting
api_count: 1
apis:
- description: REST API for managing invoicing, contacts, products, accounting, projects, employees, and CRM records inside the Holded business management platform. Authentication uses an API key passed via the `key
  name: Holded REST API
  slug: rest-api
- baseURL: https://api.holded.com/api
  baseurl_source: declared
  description: The Accounting API from Holded — 1 operation(s) for accounting.
  name: Holded Accounting API
  slug: holded-accounting-api
- baseURL: https://api.holded.com/api
  baseurl_source: declared
  description: The Crm API from Holded — 2 operation(s) for crm.
  name: Holded Crm API
  slug: holded-crm-api
- baseURL: https://api.holded.com/api
  baseurl_source: declared
  description: The Invoicing API from Holded — 15 operation(s) for invoicing.
  name: Holded Invoicing API
  slug: holded-invoicing-api
- baseURL: https://api.holded.com/api
  baseurl_source: declared
  description: The Projects API from Holded — 2 operation(s) for projects.
  name: Holded Projects API
  slug: holded-projects-api
- baseURL: https://api.holded.com/api
  baseurl_source: declared
  description: The Team API from Holded — 2 operation(s) for team.
  name: Holded Team API
  slug: holded-team-api
artifact_total: 17
collections:
- collection_type: open
  name: Holded REST Accounting API
  slug: open-holded-accounting-api
- collection_type: open
  name: Holded REST Accounting Crm API
  slug: open-holded-crm-api
- collection_type: open
  name: Holded REST Accounting Invoicing API
  slug: open-holded-invoicing-api
- collection_type: open
  name: Holded REST Accounting Projects API
  slug: open-holded-projects-api
- collection_type: open
  name: Holded REST Accounting Team API
  slug: open-holded-team-api
- collection_type: open
  name: Holded REST API
  slug: open-holded
common:
- group: other
  href: https://artifacts.apis.io/holded/capabilities/holded-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/holded-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/holded/agentic-access/holded-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/holded-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/holded/security/holded-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holded-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/holded/authentication/holded-authentication.yml
  title: ''
  type: Authentication
  url: authentication/holded-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/holdedhub
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/holded
- group: company
  title: ''
  type: Website
  url: https://www.holded.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.holded.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.holded.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.holded.com/register
- group: agent
  title: ''
  type: LlmsText
  url: https://api.holded.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.holded.com/en/blog
created: '2026-05-11'
description: Holded is a cloud-based all-in-one business management platform from Spain (now part of Visma) that combines ERP, CRM, accounting, invoicing, inventory, project management, HR, and team collaboration features for small and medium-sized businesses. The Holded REST API provides programmatic access to invoicing, contacts, products, accounting, projects, employees, and CRM data using a simple API key authentication scheme over JSON.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/holded.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.holded.com over HTTP.
  name: Holded MCP Server
  slug: holded
modified: '2026-05-11'
name: Holded
nav: Providers
network: true
overview: 'Holded publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounting API, Crm API, Invoicing API, and 3 more. Tagged areas include ERP, CRM, Accounting, Invoicing, and Business Management.


  The Holded catalog on APIs.io includes 1 Spectral governance ruleset.


  Holded''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 7 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Holded API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: holded-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.77
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 53.9
    developer_ergonomics: 19.0
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/holded/holded-2026-06-20T182811.png
security:
- kind: authentication
  name: Holded Authentication
  slug: holded-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Holded Domain Security
  slug: holded-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: holded
tags:
- ERP
- CRM
- Accounting
- Invoicing
- Business Management
- Small Business
- Spain
website: https://www.holded.com
---
