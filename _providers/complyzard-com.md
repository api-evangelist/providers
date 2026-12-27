---
access_model:
  confidence: medium
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (complyzard-document-search) that lets AI apps and agents search the Complyzard compliance document library by topic or framework, compare documents and open previ
  name: Complyzard MCP Server
  slug: complyzard-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/complyzard-com/integrations/complyzard-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/complyzard-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/complyzard-com/plans/complyzard-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/complyzard-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/complyzard-com/conventions/complyzard-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/complyzard-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/complyzard-com/authentication/complyzard-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/complyzard-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/complyzard-com/mcp/complyzard-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/complyzard-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/complyzard-com/well-known/complyzard-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/complyzard-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/complyzard-com/hosts/complyzard-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/complyzard-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/complyzard-com/vendors/complyzard-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/complyzard-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/complyzard-com/security/complyzard-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complyzard-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://complyzard.com/
- group: docs
  title: ''
  type: Documentation
  url: https://complyzard.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://complyzard.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://complyzard.com/help
- group: operate
  title: ''
  type: Contact
  url: https://complyzard.com/contact
- group: company
  title: ''
  type: About
  url: https://complyzard.com/about
- group: start
  title: ''
  type: SignUp
  url: https://complyzard.com/sign-up?returnTo=%2Faccount%2Fupload
- group: start
  title: ''
  type: Login
  url: https://complyzard.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://complyzard.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://complyzard.com/privacy
- group: commercial
  title: ''
  type: LegalNotice
  url: https://complyzard.com/legal-notice
- group: commercial
  href: https://artifacts.apis.io/complyzard-com/terms/complyzard-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/complyzard-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/complyzard-com/privacy/complyzard-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/complyzard-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/complyzard-com/eligibility/complyzard-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/complyzard-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/complyzard-com/ai-preferences/complyzard-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/complyzard-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/complyzard-com/data-license/complyzard-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/complyzard-com-data-license.yml
created: '2026-11-04'
description: Complyzard is a compliance knowledge marketplace operated by InstaBlick, LLC (a Delaware limited liability company based in Santa Monica, CA). It offers a searchable library of templates, guides, checklists and resources for compliance work across ISO 27001, SOC 2, GDPR, NIS2, NIST CSF, PCI DSS, ISO 42001 and the EU AI Act, covering information security, privacy, AI governance, risk assessments, supplier reviews, audits and incident response. Documents come from contributors and openly licensed public sources, and the library is accessible to AI apps and agents through a documented remote Model Context Protocol (MCP) server at https://complyzard.com/mcp.
image: https://complyzard.com/opengraph-image?brand=20261013
layout: provider
mcp_servers:
- description: Remote MCP server at complyzard.com over streamable HTTP; 3 tools listed.
  name: Complyzard MCP Server
  slug: complyzard-document-search
modified: '2026-11-04'
name: Complyzard
nav: Providers
network: true
overview: 'Complyzard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Governance Risk and Compliance, Information Security, and Privacy.


  Complyzard''s developer surface includes authentication, documentation, pricing, support, signup flow, and 20 more developer resources.'
plans:
- name: Complyzard Plans Pricing
  plan_count: 2
  slug: complyzard-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Complyzard Rate Limits
  slug: complyzard-com-rate-limits
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 25.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.75
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Complyzard Authentication
  slug: complyzard-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Complyzard Domain Security
  slug: complyzard-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: complyzard-com
tags:
- Company
- Compliance
- Governance Risk and Compliance
- Information Security
- Privacy
- AI Governance
- Document Marketplace
- MCP
website: https://complyzard.com/
---
