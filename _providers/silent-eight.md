---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
  href: https://artifacts.apis.io/silent-eight/security/silent-eight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silent-eight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.silenteight.com/
- group: company
  title: ''
  type: Blog
  url: https://www.silenteight.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.silenteight.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.silenteight.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.silenteight.com/legal/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.silenteight.com/legal/cookie-policy
- group: auth
  title: ''
  type: Security
  url: https://www.silenteight.com/legal/security-vulnerability-disclosure
- group: other
  title: ''
  type: Awards
  url: https://www.silenteight.com/award-and-accreditations
- group: other
  title: ''
  type: WhitePapers
  url: https://www.silenteight.com/white-papers
- group: agent
  href: https://artifacts.apis.io/silent-eight/llms/silent-eight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silent-eight-llms.txt
- group: auth
  href: https://artifacts.apis.io/silent-eight/security/silent-eight-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/silent-eight-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/silent-eight/conformance/silent-eight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/silent-eight-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/silent-eight/plans/silent-eight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/silent-eight-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/silent-eight/rate-limits/silent-eight-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/silent-eight-rate-limits.yml
- group: company
  title: ''
  type: Careers
  url: https://silenteight.teamtailor.com/jobs
- group: other
  href: https://artifacts.apis.io/silent-eight/privacy/silent-eight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silent-eight-privacy-policy.yml
coverage:
  checked: '2026-08-27'
  detail: 'Silent Eight sells Iris 7 as an enterprise platform deployed inside each bank''s own tenant (managed service, customer cloud, hybrid or on-premise) and publishes no developer surface whatsoever: its own 161-URL sitemap and its own llms.txt contain no API, SDK, endpoint, integration-guide or developer-portal link, and none of docs/developer/api/portal/app/console.silenteight.com resolve in DNS.'
  evidence:
  - status: 200
    url: https://www.silenteight.com/llms.txt
  - status: 200
    url: https://www.silenteight.com/sitemap.xml
  - status: 404
    url: https://www.silenteight.com/openapi.json
  - status: 404
    url: https://www.silenteight.com/.well-known/agent-card.json
  - status: 404
    url: https://www.silenteight.com/.well-known/security.txt
  - status: 404
    url: https://api.github.com/orgs/silenteight
  reason: no-developer-program
  state: none
created: '2026-08-27'
description: 'Silent Eight is an AI-driven financial crime compliance (FCC) technology company founded in Singapore in 2015 and operating globally. Its flagship platform, Iris 7, delivers policy-bound agentic AI that replicates the investigative judgement of experienced compliance analysts, executing explainable, auditable decisions across sanctions screening, anti-money laundering, transaction monitoring, fraud, trade surveillance and complex customer due diligence. Iris 7 is composed of AI Agents by capability (Customer Screening, Payment Screening, Transaction Monitoring, Risk Data Manager, Adverse Media, Case Manager) plus pre-built and custom agents, and is deployed as a governed decision layer on top of existing screening and monitoring systems via managed service, customer cloud, hybrid or on-premise infrastructure. In production with Tier 1 institutions since 2018, including HSBC, Standard Chartered, Emirates NBD and First Abu Dhabi Bank. Silent Eight publishes no public developer
  program: the platform is delivered under enterprise contract and integrated into each institution''s tenant, so no machine-readable API contract is published to the open web.'
image: https://framerusercontent.com/assets/3oVvOPCtRMs62t6nHwQegaxRrk.jpg
layout: provider
modified: '2026-08-27'
name: Silent Eight
nav: Providers
network: true
overview: 'Silent Eight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Crime Compliance, AML, Sanctions Screening, and Transaction Monitoring.


  Silent Eight''s developer surface includes engineering blog, support, FAQ, and 14 more developer resources.'
plans:
- name: Silent Eight Plans Pricing
  plan_count: 0
  slug: silent-eight-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Silent Eight Rate Limits
  slug: silent-eight-rate-limits
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 10.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.5
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 11.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silent-eight/silent-eight-2026-09-02T155503.png
security:
- kind: domain-security
  name: Silent Eight Domain Security
  slug: silent-eight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Silent Eight Vulnerability Disclosure
  slug: silent-eight-vulnerability-disclosure
  summary_line: Hackerone
slug: silent-eight
tags:
- Company
- Financial Crime Compliance
- AML
- Sanctions Screening
- Transaction Monitoring
- KYC
- Adverse Media
- RegTech
- Artificial Intelligence
- AI Agents
- Financial Services
- Compliance
website: https://www.silenteight.com/
---
