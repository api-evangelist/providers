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
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/cloudapper/conformance/cloudapper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudapper-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudapper/llms/cloudapper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudapper-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudapper/hosts/cloudapper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudapper-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudapper.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/cloudapper/security/cloudapper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudapper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudapper.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.cloudapper.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.cloudapper.ai/contact-us/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cloudapper.ai/
- group: other
  href: https://artifacts.apis.io/cloudapper/privacy/cloudapper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudapper-privacy-policy.yml
created: '2026-10-20'
description: CloudApper provides a no-code/low-code AI‑powered platform that modernizes legacy enterprise applications across industries such as healthcare, retail, finance, and manufacturing. Their solutions include HR automation, iPaaS integration, conversational AI, and FedRAMP‑ready cloud services, enabling organizations to build, extend, and personalize apps without writing code.
image: https://www.cloudapper.ai/wp-content/uploads/2026/09/cloudapper-ai-modernize-legacy-build-enterprise-apps.jpg
layout: provider
modified: '2026-10-20'
name: CloudApper
nav: Providers
network: true
overview: 'CloudApper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, No-Code, Low-Code, and Enterprise.


  CloudApper''s developer surface includes engineering blog, support, documentation, and 7 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 15.1
      score: 10.3
      weight: 0.15
    base: 13.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudapper/cloudapper-2026-11-03T124501.png
security:
- kind: domain-security
  name: CloudApper Domain Security
  slug: cloudapper-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cloudapper
tags:
- Company
- Artificial Intelligence
- No-Code
- Low-Code
- Enterprise
website: https://cloudapper.ai/
---
