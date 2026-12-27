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
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.talentropy.ai/
- group: design
  href: https://artifacts.apis.io/talentropyai/conformance/talentropyai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talentropyai-conformance.yml
- group: other
  href: https://artifacts.apis.io/talentropyai/hosts/talentropyai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/talentropyai-hosts.yml
- group: build
  href: https://artifacts.apis.io/talentropyai/integrations/talentropyai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/talentropyai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/talentropyai/vendors/talentropyai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/talentropyai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/talentropyai/security/talentropyai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talentropyai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talentropy.ai/
- group: start
  title: ''
  type: Login
  url: https://app.talentropy.ai/
- group: operate
  title: ''
  type: Support
  url: https://talentropy.ai/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://talentropy.ai/terms-conditions-and-privacy-policy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://talentropy.ai/terms-conditions-and-privacy-policy/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/talentropy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://talentropy.ai/terms-conditions-and-privacy-policy/
coverage:
  checked: '2026-12-24'
  detail: Talentropy's Aria page says it connects to ATS, CRM, Slack and WhatsApp "via API or webhooks", but no API reference, docs host or spec is published -- dev.talentropy.ai and app.talentropy.ai serve only a login app and every product page routes to a Request Demo form.
  evidence:
  - status: 200
    url: https://talentropy.ai/aria/
  - status: 200
    url: https://dev.talentropy.ai/
  - status: 404
    url: https://talentropy.ai/llms.txt
  - status: 404
    url: https://talentropy.ai/pricing/
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Talentropy (TALENTROPY AI LLC, a Delaware company backed by Y Combinator) builds AI tools for hiring, training and workforce decisions that embed into existing workflows. Its suite includes BucketsAI (chat over company manuals, SOPs and documents), Aria (a no-code conversational recruiting assistant that its site says connects to ATS, CRM, Slack and WhatsApp via API or webhooks), TalentRate (AI salary and demand benchmarking) and Prospect.ai (natural-language candidate search). No public developer documentation or API reference is published; access is through a request-demo form.
image: https://talentropy.ai/wp-content/uploads/2025/07/img1-1024x506.png
layout: provider
modified: '2026-12-24'
name: Talentropy
nav: Providers
network: true
overview: 'Talentropy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, Employee Training, Conversational AI, Artificial Intelligence, and Human Resources.


  Talentropy''s developer surface includes documentation, support, and 11 more developer resources.'
plans:
- name: Talentropy Plans Pricing
  plan_count: 0
  slug: talentropyai-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Talentropy Rate Limits
  slug: talentropyai-rate-limits
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.32
      facet: regulatory
      mean: 18.8
      score: 16.7
      weight: 0.15
    base: 13.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Talentropy Domain Security
  slug: talentropyai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: talentropyai
tags:
- Recruiting
- Employee Training
- Conversational AI
- Artificial Intelligence
- Human Resources
- Knowledge Management
- Talent Acquisition
website: https://talentropy.ai/
---
