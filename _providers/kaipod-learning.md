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
  score: 13.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/kaipod-learning/well-known/kaipod-learning-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaipod-learning-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaipod-learning/hosts/kaipod-learning-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaipod-learning-hosts.yml
- group: build
  href: https://artifacts.apis.io/kaipod-learning/integrations/kaipod-learning-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kaipod-learning-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kaipod-learning/vendors/kaipod-learning-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaipod-learning-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kaipod-learning/security/kaipod-learning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaipod-learning-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kaipodlearning.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.kaipodlearning.com/
- group: start
  title: ''
  type: Login
  url: https://app.kaipodlearning.com/
- group: operate
  title: ''
  type: Support
  url: https://www.kaipodlearning.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.kaipodlearning.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kaipodlearning.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kaipodlearning.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://www.kaipodlearning.com/about/
- group: company
  title: ''
  type: Careers
  url: https://kaipod-learning.breezy.hr/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kaipodco
created: '2026-12-17'
description: KaiPod Learning (kaipodlearning.com) describes itself as the nation's largest microschool network. Families use its directory to find a microschool near them, and educators use the KaiPod Catalyst program for coaching, tools and a founder community to start their own microschool. KaiPod also builds Newton, microschool management software that brings enrollment, tuition billing, attendance, family communication and learning plans into one platform. Backed by Y Combinator. No public developer API or API documentation is published on its site.
image: https://www.kaipodlearning.com/wp-content/uploads/2024/05/kaipod-favicon_buffer.svg
layout: provider
modified: '2026-12-17'
name: KaiPod Learning
nav: Providers
network: true
overview: 'KaiPod Learning is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Microschools, K-12, and School Management Software.


  KaiPod Learning''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: KaiPod Learning Plans Pricing
  plan_count: 0
  slug: kaipod-learning-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: KaiPod Learning Rate Limits
  slug: kaipod-learning-rate-limits
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 18.4
      score: 15.7
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: KaiPod Learning Domain Security
  slug: kaipod-learning-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kaipod-learning
tags:
- Company
- Education
- Microschools
- K-12
- School Management Software
- EdTech
- Tuition Billing
website: https://www.kaipodlearning.com/
---
