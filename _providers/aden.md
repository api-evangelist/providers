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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://adenhq.com/security
- group: agent
  href: https://artifacts.apis.io/aden/llms/aden-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aden-llms.txt
- group: other
  href: https://artifacts.apis.io/aden/a2a/aden-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aden-a2a.yml
- group: other
  href: https://artifacts.apis.io/aden/hosts/aden-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aden-hosts.yml
- group: other
  href: https://artifacts.apis.io/aden/vendors/aden-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aden-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://adenhq.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://adenhq.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://adenhq.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.adenhq.com/getting-started/who-is-hive-for
- group: docs
  title: ''
  type: Documentation
  url: https://docs.adenhq.com/
- group: auth
  href: https://artifacts.apis.io/aden/security/aden-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aden-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aden/security/aden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adenhq.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adenhq.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adenhq.com/terms-of-service
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.adenhq.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.adenhq.com/.well-known/skills/index.json
coverage:
  detail: Documentation pages are served as JavaScript-rendered HTML with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.adenhq.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: Aden provides a native cloud platform for AI agents, offering infrastructure such as a hypervisor, persistent memory, and secure virtual desktop instances. Their services include the Hive autonomous agent generation system, open-source OpenHive framework, and enterprise-grade networking, compute, and storage. Aden targets businesses seeking reliable, observable automation with audit trails, supporting major AI model providers. The platform emphasizes security, scalability, and deterministic execution for autonomous digital labor.
image: https://adenhq.com/og-image.png
layout: provider
modified: '2026-12-06'
name: Aden
nav: Providers
network: true
overview: 'Aden is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Cloud, Automation, and Infrastructure.


  Aden''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 20.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 21.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aden/aden-2026-12-08T091112.png
security:
- kind: domain-security
  name: Aden Domain Security
  slug: aden-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Aden Trust Center
  slug: aden-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, GDPR
slug: aden
tags:
- Company
- Artificial Intelligence
- Cloud
- Automation
- Infrastructure
website: https://adenhq.com/
---
