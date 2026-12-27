---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.withentropy.ai/
- group: auth
  href: https://artifacts.apis.io/withentropy-ai/security/withentropy-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/withentropy-ai-trust-center.yml
- group: other
  href: https://artifacts.apis.io/withentropy-ai/hosts/withentropy-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/withentropy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/withentropy-ai/vendors/withentropy-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/withentropy-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://withentropy.ai/
- group: auth
  href: https://artifacts.apis.io/withentropy-ai/security/withentropy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withentropy-ai-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withentropy.ai/term-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/entropyhealth/
coverage:
  checked: '2026-12-24'
  detail: Entropy's Framer site (homepage and terms page only, per its sitemap) and its Oneleet trust center sell a done-for-you clinic automation service booked via a demo link, with no developer docs, API reference or spec; api.withentropy.ai answers its root with a private backend's JSON 404.
  evidence:
  - status: 200
    url: https://withentropy.ai/
  - status: 200
    url: https://withentropy.ai/sitemap.xml
  - status: 200
    url: https://trust.withentropy.ai/
  - status: 525
    url: https://docs.withentropy.ai/
  - status: 404
    url: https://api.withentropy.ai/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Entropy (Y Combinator, Summer 2024) builds AI agents that automate patient intake and revenue cycle management (RCM) for specialty healthcare clinics: classifying faxed and emailed referral documents, verifying insurance eligibility across payors, handling prior authorization submissions, and challenging and resubmitting denied claims. Its automations run on Atlas, a context layer that learns each clinic''s operations, and connect to existing EHR and billing systems through APIs, browser agents and voice agents. Entropy states it is HIPAA and SOC 2 Type 2 compliant. It does not publish a public developer API. The company previously launched on YC as Remo.'
image: https://framerusercontent.com/images/E5H2Y0gurjxbQNo2V6f9MDR9o.png
layout: provider
modified: '2026-12-24'
name: Entropy
nav: Providers
network: true
overview: Entropy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Revenue Cycle Management, Patient Intake, and Prior Authorization.
plans:
- name: Entropy Plans Pricing
  plan_count: 0
  slug: withentropy-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Entropy Rate Limits
  slug: withentropy-ai-rate-limits
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 12.1
      score: 8.0
      weight: 0.15
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Entropy Domain Security
  slug: withentropy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Entropy Trust Center
  slug: withentropy-ai-trust-center
  summary_line: SOC 2 Type 2, HIPAA
slug: withentropy-ai
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Patient Intake
- Prior Authorization
- Artificial Intelligence
- AI Agents
- Y Combinator
website: https://withentropy.ai/
---
