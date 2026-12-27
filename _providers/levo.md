---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.levo.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.levo.ai/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.levo.ai/quickstart
- group: operate
  href: https://artifacts.apis.io/levo/changelog/levo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/levo-changelog.yml
- group: auth
  href: https://artifacts.apis.io/levo/authentication/levo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/levo-authentication.yml
- group: other
  href: https://artifacts.apis.io/levo/hosts/levo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/levo-hosts.yml
- group: other
  href: https://artifacts.apis.io/levo/vendors/levo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/levo-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/levoai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.levo.ai/changelog
- group: auth
  href: https://artifacts.apis.io/levo/security/levo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://levo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.levo.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.levo.ai/resources/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.levo.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/levo/terms/levo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/levo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/levo/privacy/levo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/levo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/levo/eligibility/levo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/levo-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/levoai/levo-agent-plugins
created: '2026-10-21'
description: Levo provides an AI‑powered API security platform that protects both traditional APIs and emerging AI‑driven services. The solution offers runtime visibility, threat detection, red‑teaming, and governance across the entire application stack, integrating with CI/CD pipelines and supporting compliance for industries such as banking, insurance, healthcare, and retail. Levo’s platform unifies API and AI security, delivering real‑time risk insights, automated policy enforcement, and detailed reporting to help organizations secure complex, dynamic micro‑service architectures and AI models.
image: https://cdn.prod.website-files.com/68d0ca01084046ac052b0d8d/68e354afe74b7b9c68f91e54_d5889fa56eef309d6a1e006a97e83701_Levo%27s%20Open%20Graph%20Logo.svg
layout: provider
modified: '2026-10-21'
name: Levo
nav: Providers
network: true
overview: 'Levo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Artificial Intelligence, and Platform.


  Levo''s developer surface includes getting-started guide, changelog, authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 18.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.57
  coverage:
    artifact_dirs: 13
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/levo/levo-2026-11-03T134827.png
security:
- kind: authentication
  name: Levo Authentication
  slug: levo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Levo Domain Security
  slug: levo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: levo
tags:
- Company
- Security
- Artificial Intelligence
- Platform
website: https://levo.ai/
---
