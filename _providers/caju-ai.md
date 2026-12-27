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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/caju-ai/llms/caju-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caju-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/caju-ai/hosts/caju-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caju-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/caju-ai/vendors/caju-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caju-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.caju.ai/privacy-and-terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://www.caju.ai/blog
- group: auth
  href: https://artifacts.apis.io/caju-ai/security/caju-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caju-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.caju.ai/
- group: other
  href: https://artifacts.apis.io/caju-ai/privacy/caju-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caju-ai-privacy-policy.yml
coverage:
  checked: '2026-10-06'
  detail: The website loads content via JavaScript and no machine‑readable API documentation was found.
  evidence:
  - status: 200
    url: https://www.caju.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-06'
description: Caju AI provides a generative AI‑powered customer engagement platform for regulated organizations. It captures, archives, and analyses communications across channels like WhatsApp, SMS, iMessage, Signal, Telegram, and WeChat, delivering actionable intelligence, compliance support, and CRM insights. The solution serves life sciences, financial services, manufacturing, healthcare, and education sectors, offering integrations with Microsoft Teams and other enterprise tools.
image: https://static.wixstatic.com/media/e89baa_29003a7fb09f49e988ecaa87dec18be7%7Emv2.png/v1/fit/w_2500,h_1330,al_c/e89baa_29003a7fb09f49e988ecaa87dec18be7%7Emv2.png
layout: provider
modified: '2026-10-06'
name: Caju AI
nav: Providers
network: true
overview: 'Caju AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Engagement, Generative AI, Compliance, Mobile Messaging, and Life Sciences.


  Caju AI''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caju-ai/caju-ai-2026-11-03T122948.png
security:
- kind: domain-security
  name: Caju AI Domain Security
  slug: caju-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: caju-ai
tags:
- Customer Engagement
- Generative AI
- Compliance
- Mobile Messaging
- Life Sciences
- Financial Services
- Healthcare
- Enterprise
website: https://www.caju.ai/
---
