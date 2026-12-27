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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/startraven-com/plans/startraven-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/startraven-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/startraven-com/llms/startraven-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/startraven-com-llms.txt
- group: other
  href: https://artifacts.apis.io/startraven-com/hosts/startraven-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/startraven-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/startraven-com/integrations/startraven-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/startraven-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/startraven-com/vendors/startraven-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/startraven-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/startraven-com/security/startraven-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/startraven-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/startraven-com/security/startraven-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/startraven-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://startraven.com
- group: company
  title: ''
  type: Blog
  url: https://startraven.com/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://startraven.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://startraven.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://incident.startraven.com/pricing
- group: operate
  title: ''
  type: Contact
  url: https://startraven.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/raven-ai-labs
- group: other
  title: ''
  type: X
  url: https://x.com/startraven
- group: other
  title: ''
  type: DataResidency
  url: https://startraven.com/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://startraven.com/privacy-policy
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://startraven.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Raven provides frontier AI solutions for process plants, automating time‑consuming technical work across operations, maintenance, safety, and procurement. The platform works directly with a plant’s documents and systems to prepare isolation plans, support incident investigations, clean materials data, and evaluate vendor bids, with engineers reviewing and approving the outputs. Its products are Raven Knowledge (smart P&IDs and a plant information model checked against SAP or Maximo), Raven Work and Raven Incident. Raven states the plant information model is available to customers over API and MCP, but it publishes no public API documentation.
image: https://startraven.com/logo/raven_logo_black.png
layout: provider
modified: '2026-12-23'
name: Raven
nav: Providers
network: true
overview: 'Raven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Process Plants, Maintenance, Safety, and Procurement.


  Raven''s developer surface includes engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Raven Plans Pricing
  plan_count: 3
  slug: startraven-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Raven Rate Limits
  slug: startraven-com-rate-limits
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 15.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Raven Domain Security
  slug: startraven-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Raven Vulnerability Disclosure
  slug: startraven-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: startraven-com
tags:
- Artificial Intelligence
- Process Plants
- Maintenance
- Safety
- Procurement
- Engineering
website: https://startraven.com
---
