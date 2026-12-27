---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: LFX is the Linux Foundation's developer and community platform offering insights, tooling, and project lifecycle management for open source contributors and member organizations.
  name: LFX Platform
  slug: lfx-platform
- description: Programmatic access to Linux Foundation project resources, member data, and open source ecosystem information across hosted foundations such as CNCF, OpenSSF, OpenJS, LF Networking, LF Decentralized T
  name: Linux Foundation Projects
  slug: linux-foundation-projects
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/linux-foundation/plans/linux-foundation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linux-foundation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/linux-foundation/rate-limits/linux-foundation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linux-foundation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linux-foundation/finops/linux-foundation-finops.yml
  title: ''
  type: FinOps
  url: finops/linux-foundation-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.linuxfoundation.org/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.linuxfoundation.org/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/linux-foundation/security/linux-foundation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linux-foundation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linux-foundation/security/linux-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linux-foundation-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-linux-foundation
- group: docs
  title: Linux Foundation Documentation
  type: Documentation
  url: https://www.linuxfoundation.org/projects
- group: build
  title: LF Engineering GitHub
  type: GitHubOrg
  url: https://github.com/LF-Engineering
- group: company
  title: Linux Foundation Website
  type: Website
  url: https://www.linuxfoundation.org/
created: '2026-03-16'
description: The Linux Foundation is a nonprofit technology consortium that supports open source projects and ecosystems. It provides a neutral home for collaboration on open source software, hardware, standards, and data, and hosts hundreds of projects including the Linux kernel, Kubernetes, Node.js, PyTorch, OpenSSF, CNCF, RISC-V, and FINOS. The LFX platform offers tooling and insights for open source contributors and member organizations.
finops:
- has_sources: false
  method: generated
  name: Linux Foundation Finops
  primary_unit: request
  service_category: API
  slug: linux-foundation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linux-foundation.png
layout: provider
modified: '2026-10-06'
name: Linux Foundation
nav: Providers
network: true
overview: 'Linux Foundation is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Linux Foundation, Non-Profit, Open Source, Technology, and LFX.


  Linux Foundation''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Linux Foundation Plans Pricing
  plan_count: 3
  slug: linux-foundation-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Linux Foundation Rate Limits
  slug: linux-foundation-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linux-foundation/linux-foundation-2026-06-20T184551.png
security:
- kind: domain-security
  name: Linux Foundation Domain Security
  slug: linux-foundation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Linux Foundation Vulnerability Disclosure
  slug: linux-foundation-vulnerability-disclosure
  summary_line: no policy recorded
slug: linux-foundation
tags:
- Linux Foundation
- Non-Profit
- Open Source
- Technology
- LFX
website: https://www.linuxfoundation.org/
---
