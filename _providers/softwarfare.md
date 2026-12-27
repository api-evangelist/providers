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
  href: https://artifacts.apis.io/softwarfare/llms/softwarfare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/softwarfare-llms.txt
- group: other
  href: https://artifacts.apis.io/softwarfare/hosts/softwarfare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/softwarfare-hosts.yml
- group: auth
  href: https://artifacts.apis.io/softwarfare/security/softwarfare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/softwarfare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.softwarfare.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.softwarfare.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.softwarfare.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.softwarfare.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.softwarfare.com/
- group: operate
  title: ''
  type: Support
  url: https://www.softwarfare.com/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.softwarfare.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/softwarfare
- group: commercial
  title: ''
  type: Pricing
  url: https://www.softwarfare.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.softwarfare.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/softwarfare/privacy/softwarfare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/softwarfare-privacy-policy.yml
created: '2026-10-21'
description: SOFTwarfare provides a comprehensive platform for zero‑trust identity and passwordless authentication, enabling enterprises to secure access across devices, applications, and environments. Their solutions include desktop login, single sign‑on (SSO), privileged access management, and secured integration, targeting verticals such as defense, research institutes, and corporate enterprises. The company emphasizes a modern, user‑centric approach to cyber defense, offering demos, case studies, and extensive resources to help organizations defend assets against cyber attacks.
image: https://irp.cdn-website.com/3fa04bd0/dms3rep/multi/opt/SOFTwarfare+Logo+Web+Black+NoR-5f75ddd0-1920w.png
layout: provider
modified: '2026-10-21'
name: SOFTwarfare
nav: Providers
network: true
overview: 'SOFTwarfare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Identity, Authentication, and Zero Trust.


  SOFTwarfare''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 8 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 19.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/softwarfare/softwarfare-2026-11-03T143458.png
security:
- kind: domain-security
  name: SOFTwarfare Domain Security
  slug: softwarfare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: softwarfare
tags:
- Company
- Security
- Identity
- Authentication
- Zero Trust
website: https://www.softwarfare.com/
---
