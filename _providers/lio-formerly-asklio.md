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
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/lio-formerly-asklio/conformance/lio-formerly-asklio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lio-formerly-asklio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lio-formerly-asklio/llms/lio-formerly-asklio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lio-formerly-asklio-llms.txt
- group: other
  href: https://artifacts.apis.io/lio-formerly-asklio/hosts/lio-formerly-asklio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lio-formerly-asklio-hosts.yml
- group: build
  href: https://artifacts.apis.io/lio-formerly-asklio/integrations/lio-formerly-asklio-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lio-formerly-asklio-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.lio.ai
- group: auth
  href: https://artifacts.apis.io/lio-formerly-asklio/security/lio-formerly-asklio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lio-formerly-asklio-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.lio.ai/about-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.lio.ai/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.lio.ai/careers
- group: start
  title: ''
  type: Demo
  url: https://www.lio.ai/demo
- group: auth
  title: ''
  type: Security
  url: https://www.lio.ai/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.lio.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lio.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lio.ai/legal/privacy-policy
- group: other
  title: ''
  type: Imprint
  url: https://www.lio.ai/legal/imprint
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lio-ai/
created: '2026-12-23'
description: Lio (formerly askLio; legal entity Lio Technologies GmbH, Munich, Germany, with a New York office) is a Y Combinator-backed company building an AI procurement workforce for global enterprises. Its multi-agent system automates procurement work such as guided buying, purchase-request-to-purchase-order processing, PO management, invoice agents, supplier relationship management, strategic procurement and tail-spend savings on top of an enterprise's existing stack. The askLio domain (asklio.ai) now redirects to lio.ai. No public developer API or documentation is advertised on its site.
image: https://framerusercontent.com/images/xCMof6r3qEYchiJl68Pc6KL4.jpg
layout: provider
modified: '2026-12-23'
name: Lio
nav: Providers
network: true
overview: Lio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Artificial Intelligence, AI Agents, and Multi-Agent Systems.
plans:
- name: Lio Plans Pricing
  plan_count: 0
  slug: lio-formerly-asklio-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Lio Rate Limits
  slug: lio-formerly-asklio-rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 11.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.93
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    mcp: derived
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
  name: Lio Domain Security
  slug: lio-formerly-asklio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lio-formerly-asklio
tags:
- Company
- Procurement
- Artificial Intelligence
- AI Agents
- Multi-Agent Systems
- Invoice Processing
- Supplier Management
- Enterprise Software
website: https://www.lio.ai
---
