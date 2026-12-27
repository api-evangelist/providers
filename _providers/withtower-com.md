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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.withtower.com/
- group: auth
  href: https://artifacts.apis.io/withtower-com/security/withtower-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/withtower-com-trust-center.yml
- group: design
  href: https://artifacts.apis.io/withtower-com/conformance/withtower-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/withtower-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/withtower-com/hosts/withtower-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/withtower-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/withtower-com/security/withtower-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withtower-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withtower.com/
- group: start
  title: ''
  type: Login
  url: https://portal.ca.withtower.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withtower.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withtower.com/terms
- group: other
  title: ''
  type: DataResidency
  url: https://www.withtower.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.withtower.com/privacy
coverage:
  checked: '2026-12-24'
  detail: Tower Software Labs sells its due-diligence product only as a sign-in web app at portal.ca.withtower.com; www.withtower.com links no docs, API reference or developer page, its sitemap lists only /, /terms, /privacy and /deal-room, and no OpenAPI/GraphQL/MCP surface answered on its hosts.
  evidence:
  - status: 200
    url: https://www.withtower.com/
  - status: 200
    url: https://www.withtower.com/sitemap.xml
  - status: 200
    url: https://portal.ca.withtower.com/
  - status: 404
    url: https://www.withtower.com/integrations
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tower (Tower Software Labs Inc., marketed as Tower AI) builds AI-powered due diligence software for M&A, legal and commercial real estate teams. Each asset or transaction gets a dedicated workspace where Tower collects documents from record systems and data rooms, organizes and renames them, and extracts structured findings such as change-of-control and liability terms, with customer data hosted in U.S. or Canadian regions. Tower is backed by Y Combinator, holds a SOC 2 Type II report, and does not publish a public API or developer program.
image: https://framerusercontent.com/images/RAYv6UG0nRLwomYSlMEB5R2vA58.png
layout: provider
modified: '2026-12-24'
name: Tower
nav: Providers
network: true
overview: Tower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Due Diligence, Mergers and Acquisitions, and Legal Tech.
plans:
- name: Tower Plans Pricing
  plan_count: 0
  slug: withtower-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Tower Rate Limits
  slug: withtower-com-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 15.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tower Domain Security
  slug: withtower-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tower Trust Center
  slug: withtower-com-trust-center
  summary_line: SOC 2 Type 2
slug: withtower-com
tags:
- Company
- Artificial Intelligence
- Due Diligence
- Mergers and Acquisitions
- Legal Tech
- Commercial Real Estate
- Document Management
- Y Combinator
website: https://www.withtower.com/
---
