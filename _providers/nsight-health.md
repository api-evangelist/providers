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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nsightcare.com/terms-conditions/
- group: auth
  title: ''
  type: Compliance
  url: https://nsightcare.com/compliance/
- group: agent
  href: https://artifacts.apis.io/nsight-health/llms/nsight-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nsight-health-llms.txt
- group: other
  href: https://artifacts.apis.io/nsight-health/hosts/nsight-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nsight-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/nsight-health/vendors/nsight-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nsight-health-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://nsightcare.com/leadership/
- group: auth
  href: https://artifacts.apis.io/nsight-health/security/nsight-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nsight-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nsight-health/security/nsight-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nsight-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nsightcare.com/
- group: company
  title: ''
  type: Blog
  url: https://nsightcare.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://nsightcare.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nsightcare.com/privacy-policy/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://blog.nsightcare.com/mcp
  - status: 200
    url: https://nsightcare.com/
  reason: no-developer-program
  state: none
created: '2026-11-15'
description: Nsight Health provides AI‑enabled remote patient monitoring and chronic care management solutions for healthcare providers. Their platform integrates with over 50 EMR systems, offering programs such as Remote Patient Monitoring (RPM), Chronic Care Management (CCM), Principal Care Management (PCM) and Behavioral Health Integration (BHI). The company serves health plans, hospitals, and independent practices, aiming to improve outcomes, close care gaps, and reduce costs through data‑driven care pathways.
image: https://nsightcare.com/wp-content/uploads/2026/01/Nsight-Health-Remote-Patient-Monitoring-Solution.png
layout: provider
modified: '2026-11-15'
name: Nsight Health
nav: Providers
network: true
overview: 'Nsight Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Remote Monitoring, Chronic Care, Artificial Intelligence, and Telehealth.


  Nsight Health''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 13.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nsight Health Domain Security
  slug: nsight-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Nsight Health Trust Center
  slug: nsight-health-trust-center
  summary_line: HIPAA
slug: nsight-health
tags:
- Healthcare
- Remote Monitoring
- Chronic Care
- Artificial Intelligence
- Telehealth
website: https://nsightcare.com/
---
