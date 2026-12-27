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
    agent_skills: partial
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
    mcp_registry_listing: listed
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
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, read-only, unauthenticated remote MCP server (registry name com.captiatechnology/knowledge, streamable HTTP) exposing Captia Technology's industrial glossary, published resource search, the in
  name: Captia Industrial Knowledge MCP Server
  slug: captia-industrial-knowledge-mcp
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/captiatechnology-com/conventions/captiatechnology-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/captiatechnology-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/captiatechnology-com/security/captiatechnology-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/captiatechnology-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/captiatechnology-com/lifecycle/captiatechnology-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/captiatechnology-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/captiatechnology-com/conformance/captiatechnology-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/captiatechnology-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/captiatechnology-com/llms/captiatechnology-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/captiatechnology-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/captiatechnology-com/well-known/captiatechnology-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/captiatechnology-com-security.txt
- group: auth
  href: https://artifacts.apis.io/captiatechnology-com/well-known/captiatechnology-com-captiatechnology-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/captiatechnology-com-captiatechnology-security.txt
- group: agent
  href: https://artifacts.apis.io/captiatechnology-com/well-known/captiatechnology-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/captiatechnology-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/captiatechnology-com/hosts/captiatechnology-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/captiatechnology-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/captiatechnology-com/vendors/captiatechnology-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/captiatechnology-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/captiatechnology-com/security/captiatechnology-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/captiatechnology-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/captiatechnology-com/security/captiatechnology-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captiatechnology-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.captiatechnology.com/
- group: company
  title: ''
  type: About
  url: https://www.captiatechnology.com/en/about/
- group: docs
  title: ''
  type: Documentation
  url: https://www.captiatechnology.com/en/mcp/
- group: agent
  title: ''
  type: MCPServer
  url: https://www.captiatechnology.com/en/mcp/
- group: agent
  title: ''
  type: LLMSTxt
  url: https://www.captiatechnology.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.captiatechnology.com/en/resources/
- group: operate
  title: ''
  type: Support
  url: https://www.captiatechnology.com/en/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.captiatechnology.com/en/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.captiatechnology.com/en/legal/aviso-legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.captiatechnology.com/en/legal/privacidad/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.captiatechnology.com/en/legal/cookies/
- group: company
  title: ''
  type: Careers
  url: https://www.captiatechnology.com/en/trabaja-con-nosotros/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/captia-technology
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/captia-technology
- group: other
  href: https://artifacts.apis.io/captiatechnology-com/privacy/captiatechnology-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/captiatechnology-com-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/captia-technology/RESUMEN-VIDEOS
created: '2026-11-03'
description: 'Captia Technology (Captia Technology, S.L., NIF B55399489) is an industrial engineering and system integration company in Valencia, Spain. It connects OT/IT systems, machines, sensors, energy, data, ERP (including Odoo implementation) and AI to turn fragmented plants into connected, measurable operations for European manufacturers, organised as five capabilities: Captia Consulting, Captia Connect, Captia AI, Captia Energy and Captia Service, plus an industrial data platform. It publishes a public, read-only, unauthenticated MCP server (com.captiatechnology/knowledge) offering an industrial glossary, protocol reference, technical resource search and OEE calculation. It is a distinct entity from CAPTIA Ingenieria, S.L.U. (captia.es).'
image: https://www.captiatechnology.com/icon.svg
json_schemas:
- name: Captiatechnology Com Mcp Tools List
  property_count: 0
  slug: captiatechnology-com-mcp-tools-list
layout: provider
mcp_servers:
- description: ''
  name: Captia Technology MCP Server
  slug: https-www-captiatechnology-com-en-mcp
modified: '2026-11-03'
name: Captia Technology
nav: Providers
network: true
overview: 'Captia Technology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial Automation, Industrial IoT, System Integration, and Energy.


  Captia Technology''s developer surface includes documentation, engineering blog, support, FAQ, and 24 more developer resources.'
plans:
- name: Captia Technology Plans Pricing
  plan_count: 0
  slug: captiatechnology-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Captia Technology Rate Limits
  slug: captiatechnology-com-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 13.2
      score: 20.1
      weight: 0.15
    base: 23.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.51
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.4
    catalog_earned_first_party: 0.0
    catalog_gap: 72.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 22.6
    discoverability: 85.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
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
  previous_composite: 24.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/captiatechnology-com/captiatechnology-com-2026-12-08T195350.png
security:
- kind: authentication
  name: Captia Technology Authentication
  slug: captiatechnology-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Captia Technology Domain Security
  slug: captiatechnology-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Captia Technology Vulnerability Disclosure
  slug: captiatechnology-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: captiatechnology-com
tags:
- Company
- Industrial Automation
- Industrial IoT
- System Integration
- Energy
- Artificial Intelligence
- MCP
- Manufacturing
- Odoo
- Spain
website: https://www.captiatechnology.com/
---
