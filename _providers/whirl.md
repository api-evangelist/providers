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
- group: company
  title: ''
  type: Website
  url: https://www.whirlai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.whirlai.com/post/news-center
- group: operate
  title: ''
  type: Support
  url: https://www.whirlai.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.whirlai.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whirl-ai/
- group: auth
  href: https://artifacts.apis.io/whirl/security/whirl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/whirl-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.whirlai.com/security
- group: auth
  href: https://artifacts.apis.io/whirl/security/whirl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whirl-domain-security.yml
- group: other
  href: https://artifacts.apis.io/whirl/privacy/whirl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/whirl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/whirl/compliance/whirl-compliance.yml
  title: ''
  type: Attestations
  url: compliance/whirl-compliance.yml
created: '2026-07-17'
description: Whirl AI is an enterprise IT platform that uses AI agents to help IT teams understand, enhance, and transform business processes and core systems. It automates research and impact analysis, generates business requirements, epics and user stories, and accelerates configuration and code changes across applications and integrations, compressing enterprise system changes from weeks and months into days and hours. Whirl runs on dedicated single-tenant AWS infrastructure per customer with immutable, versioned, auditable pipelines (no SSH access), FIDO2 device-based access, and SOC 2 Type II compliance. Founded by former Snowflake CIO Sunny Bedi and backed by ICONIQ, with advisors from Okta, Splunk, and VMware.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whirl.png
layout: provider
modified: '2026-07-21'
name: Whirl
nav: Providers
network: true
overview: 'Whirl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise IT, IT Operations, and AI Agents.


  Whirl''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.55
  coverage:
    artifact_dirs: 6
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/whirl/whirl-2026-09-02T170701.png
security:
- kind: domain-security
  name: Whirl Domain Security
  slug: whirl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Whirl Trust Center
  slug: whirl-trust-center
  summary_line: SOC 2
slug: whirl
tags:
- Company
- Artificial Intelligence
- Enterprise IT
- IT Operations
- AI Agents
- Business Process
- Automation
- Trust Center
website: https://www.whirlai.com/
---
