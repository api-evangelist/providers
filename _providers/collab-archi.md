---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: documented
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Key-authenticated REST API (x-api-key header) that lets third-party software such as an ERP, document management system or script read ArchiCollab projects with the key holder's rights and, when the k
  name: ArchiCollab REST API
  slug: archicollab-rest-api
- description: Remote MCP server (Streamable HTTP, OAuth 2.1) listed in the official MCP Registry as archi.collab/archicollab, letting assistants such as Claude, ChatGPT and Gemini query projects, plans, annotations
  name: ArchiCollab MCP Server
  slug: archicollab-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/collab-archi/rate-limits/collab-archi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/collab-archi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/collab-archi/plans/collab-archi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/collab-archi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/collab-archi/conventions/collab-archi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/collab-archi-conventions.yml
- group: design
  href: https://artifacts.apis.io/collab-archi/conventions/collab-archi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/collab-archi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/collab-archi/authentication/collab-archi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/collab-archi-authentication.yml
- group: operate
  href: https://artifacts.apis.io/collab-archi/lifecycle/collab-archi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/collab-archi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/collab-archi/lifecycle/collab-archi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/collab-archi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/collab-archi/errors/collab-archi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/collab-archi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/collab-archi/conformance/collab-archi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/collab-archi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/collab-archi/llms/collab-archi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/collab-archi-llms.txt
- group: agent
  href: https://artifacts.apis.io/collab-archi/mcp/collab-archi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/collab-archi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/collab-archi/well-known/collab-archi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/collab-archi-well-known.yml
- group: other
  href: https://artifacts.apis.io/collab-archi/hosts/collab-archi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collab-archi-hosts.yml
- group: build
  href: https://artifacts.apis.io/collab-archi/integrations/collab-archi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/collab-archi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/collab-archi/vendors/collab-archi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/collab-archi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/collab-archi/security/collab-archi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collab-archi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://collab.archi/
- group: docs
  title: ''
  type: Documentation
  url: https://collab.archi/help
- group: operate
  title: ''
  type: Support
  url: https://collab.archi/help
- group: company
  title: ''
  type: Blog
  url: https://collab.archi/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://collab.archi/pricing
- group: company
  title: ''
  type: About
  url: https://collab.archi/about
- group: operate
  title: ''
  type: Contact
  url: https://collab.archi/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://collab.archi/legal/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://collab.archi/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://collab.archi/legal/security-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://collab.archi/llms.txt
- group: commercial
  href: https://artifacts.apis.io/collab-archi/terms/collab-archi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/collab-archi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/collab-archi/privacy/collab-archi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/collab-archi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/collab-archi/eligibility/collab-archi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/collab-archi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/collab-archi/data-license/collab-archi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/collab-archi-data-license.yml
created: '2026-11-04'
description: ArchiCollab (collab.archi) is a French collaboration software for architecture agencies, published by Groupe J (Amnéville, France). Teams and clients annotate PDF plans together in real time, share project documents via a link without client accounts, compare plan versions, work offline from the job site and export a final PDF with all annotations; data is hosted in France and GDPR-compliant. Pricing starts with a free trial of 3 projects, then 50 EUR/month unlimited. The company lists an OAuth-protected remote MCP server (archi.collab/archicollab, https://collab.archi/api/mcp) in the official MCP Registry for querying projects, documents, annotations and team activity.
image: https://collab.archi/opengraph-image
layout: provider
mcp_servers:
- description: 'Interrogez vos projets ArchiCollab : plans, annotations, équipe. Répondez et exportez le PDF. OAuth. (registry v1.1.0)'
  name: ArchiCollab MCP Server
  slug: archicollab-mcp-server
modified: '2026-11-04'
name: ArchiCollab
nav: Providers
network: true
overview: 'ArchiCollab is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Architecture, Collaboration, PDF Annotation, and Construction.


  ArchiCollab''s developer surface includes authentication, documentation, support, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: ArchiCollab Plans Pricing
  plan_count: 2
  slug: collab-archi-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: ArchiCollab Rate Limits
  slug: collab-archi-rate-limits
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 27.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.95
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ArchiCollab Authentication
  slug: collab-archi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ArchiCollab Domain Security
  slug: collab-archi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: collab-archi
tags:
- Company
- Architecture
- Collaboration
- PDF Annotation
- Construction
- Document Management
- MCP
- Software-as-a-Service
- France
website: https://collab.archi/
---
