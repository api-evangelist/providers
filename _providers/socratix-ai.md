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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getsocratix.ai/
- group: auth
  href: https://artifacts.apis.io/socratix-ai/security/socratix-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/socratix-ai-trust-center.yml
- group: design
  href: https://artifacts.apis.io/socratix-ai/lifecycle/socratix-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/socratix-ai-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/socratix-ai/hosts/socratix-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/socratix-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/socratix-ai/integrations/socratix-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/socratix-ai-integration-edges.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getsocratix.ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getsocratix.ai/
- group: auth
  href: https://artifacts.apis.io/socratix-ai/security/socratix-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socratix-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsocratix.ai
- group: company
  title: ''
  type: Blog
  url: https://getsocratix.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://getsocratix.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsocratix.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsocratix.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/socratix-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/getsocratix
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getsocratix.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.getsocratix.ai/subprocessors
coverage:
  checked: '2026-12-23'
  detail: getsocratix.ai is a demo-led marketing site for its fraud and compliance AI coworkers with no developer docs, API reference, llms.txt or published contract (/docs and /llms.txt return 404, contract probes of getsocratix.ai and api.getsocratix.ai found nothing); customer system connections are scoped through sales.
  evidence:
  - status: 200
    url: https://getsocratix.ai/
  - status: 404
    url: https://getsocratix.ai/docs
  - status: 404
    url: https://getsocratix.ai/llms.txt
  - status: 200
    url: https://getsocratix.ai/solutions
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Socratix AI builds AI coworkers for fraud, financial-crime and compliance teams at banks, credit unions, fintechs and marketplaces. Its agents gather evidence from core banking activity, device intelligence, check images, screening hits and analyst notes into one investigation workspace, assess risk and recommend action across check, ACH, wire and card fraud, account takeover, SAR filings, transaction monitoring, OFAC screening and compliance reviews. Backed by Y Combinator; it publishes no public developer API, and connections to systems such as Jack Henry and Fiserv are scoped per customer.
image: https://getsocratix.ai/og-image.png
layout: provider
modified: '2026-12-23'
name: Socratix AI
nav: Providers
network: true
overview: 'Socratix AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fraud Prevention, Financial Crime, Compliance, and Artificial Intelligence.


  Socratix AI''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 20.4
      score: 17.4
      weight: 0.15
    base: 14.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Socratix AI Domain Security
  slug: socratix-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Socratix AI Trust Center
  slug: socratix-ai-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II
slug: socratix-ai
tags:
- Company
- Fraud Prevention
- Financial Crime
- Compliance
- Artificial Intelligence
- AI Agents
- Banking
- AML
website: https://getsocratix.ai
---
