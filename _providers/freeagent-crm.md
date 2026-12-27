---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/freeagent-crm/plans/freeagent-crm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freeagent-crm-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://servis.ai/security/
- group: design
  href: https://artifacts.apis.io/freeagent-crm/conformance/freeagent-crm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freeagent-crm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freeagent-crm/llms/freeagent-crm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freeagent-crm-llms.txt
- group: agent
  href: https://artifacts.apis.io/freeagent-crm/well-known/freeagent-crm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freeagent-crm-well-known.yml
- group: other
  href: https://artifacts.apis.io/freeagent-crm/hosts/freeagent-crm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freeagent-crm-hosts.yml
- group: other
  href: https://artifacts.apis.io/freeagent-crm/vendors/freeagent-crm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freeagent-crm-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.servis.ai/
- group: auth
  title: ''
  type: Security
  url: https://servis.ai/legal/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://servis.ai/pricing/
- group: auth
  href: https://artifacts.apis.io/freeagent-crm/security/freeagent-crm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/freeagent-crm-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/freeagent-crm/security/freeagent-crm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freeagent-crm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freeagent-crm/security/freeagent-crm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freeagent-crm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://servis.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://servis.ai/docs/
- group: operate
  title: ''
  type: Support
  url: https://servis.ai/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://servis.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://servis.ai/legal/product-privacy-policy/
coverage:
  checked: '2026-12-02'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://servis.ai/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: FreeAgent CRM provides a cloud‑based customer relationship management platform tailored for small and medium‑size businesses. It offers contact management, sales pipeline tracking, email integration, task automation, and analytics to help teams streamline their sales and support processes. The service emphasizes ease of use, customizable workflows, and integration with popular tools such as Gmail, Outlook, and third‑party marketing platforms.
image: https://servis.ai/wp-content/uploads/2026/08/servis-home-thumb-live-scaled-1.png
layout: provider
modified: '2026-12-02'
name: FreeAgent CRM
nav: Providers
network: true
overview: 'FreeAgent CRM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, Software-as-a-Service, Sales, Marketing, and Automation.


  FreeAgent CRM''s developer surface includes pricing, documentation, support, engineering blog, and 14 more developer resources.'
plans:
- name: FreeAgent CRM Plans Pricing
  plan_count: 1
  slug: freeagent-crm-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 23.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freeagent-crm/freeagent-crm-2026-12-08T210742.png
security:
- kind: domain-security
  name: FreeAgent CRM Domain Security
  slug: freeagent-crm-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FreeAgent CRM Vulnerability Disclosure
  slug: freeagent-crm-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: FreeAgent CRM Trust Center
  slug: freeagent-crm-trust-center
  summary_line: ISO 27001, HIPAA, GDPR, CSA STAR
slug: freeagent-crm
tags:
- CRM
- Software-as-a-Service
- Sales
- Marketing
- Automation
- Small Business
website: https://servis.ai/
---
