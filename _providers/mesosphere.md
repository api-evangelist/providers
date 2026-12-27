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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/mesosphere/hosts/mesosphere-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mesosphere-hosts.yml
- group: other
  href: https://artifacts.apis.io/mesosphere/vendors/mesosphere-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mesosphere-vendors.yml
- group: build
  href: https://artifacts.apis.io/mesosphere/packages/mesosphere-packages.yml
  title: ''
  type: SDKs
  url: packages/mesosphere-packages.yml
- group: build
  href: https://artifacts.apis.io/mesosphere/packages/mesosphere-packages.yml
  title: ''
  type: Packages
  url: packages/mesosphere-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.nutanix.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nutanix.com/legal/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nutanix.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.nutanix.com/products/community-edition/register
- group: auth
  title: ''
  type: Security
  url: https://www.nutanix.com/products/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nutanix.com/trust/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nutanix.com/it/products/frame/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.nutanix.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.nutanix.com/company/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.nutanix.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://portal.nutanix.com/docs/Nutanix-Community-Edition-Getting-Started-v2_0:Nutanix-Community-Edition-Getting-Started-v2_0
- group: docs
  title: ''
  type: Documentation
  url: https://developers.nutanix.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nutanix
- group: auth
  href: https://artifacts.apis.io/mesosphere/security/mesosphere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mesosphere-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nutanix.com/d2iq
created: '2026-12-15'
description: D2iQ, now part of Nutanix, provides a modern, cloud‑native platform that simplifies the deployment, management, and scaling of Kubernetes clusters and containerized applications. The company offers tools for GitOps, fleet management, and automated upgrades, helping enterprises achieve reliable, secure, and efficient operations across hybrid and multi‑cloud environments. D2iQ’s solutions integrate with Nutanix’s infrastructure to deliver a unified experience for developers and operators, emphasizing automation, observability, and enterprise‑grade security.
image: https://www.nutanix.com/content/dam/nutanix/images/img-default-og.png
layout: provider
modified: '2026-12-15'
name: D2iQ
nav: Providers
network: true
overview: 'D2iQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Kubernetes, DevOps, Automation, and Enterprise.


  D2iQ''s developer surface includes signup flow, pricing, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 23.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 51.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: D2iQ Domain Security
  slug: mesosphere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mesosphere
tags:
- Cloud
- Kubernetes
- DevOps
- Automation
- Enterprise
website: https://www.nutanix.com/d2iq
---
