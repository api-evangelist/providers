---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hippo-scribe/plans/hippo-scribe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hippo-scribe-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hippo-scribe/hosts/hippo-scribe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hippo-scribe-hosts.yml
- group: build
  href: https://artifacts.apis.io/hippo-scribe/integrations/hippo-scribe-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hippo-scribe-integration-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.docs.google.com/
- group: auth
  href: https://artifacts.apis.io/hippo-scribe/security/hippo-scribe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hippo-scribe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gethipposcribe.com
- group: company
  title: ''
  type: Blog
  url: https://gethipposcribe.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.gethipposcribe.com
- group: start
  title: ''
  type: SignUp
  url: https://app.gethipposcribe.com
- group: commercial
  title: ''
  type: Pricing
  url: https://gethipposcribe.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.google.com/document/d/e/2PACX-1vScLiI1fwo6md4ETPo9I3AmW6MjMIdNH_mlOvOJGNMZUphptuECy1tOwV8Gq-i1ocgg-XNBzKIxt1Fo/pub
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.google.com/document/d/e/2PACX-1vS1ZzrWZJ3RBy7yP-p9ZnpbwtKbAbd6341on9hB2APR1UKGM8GPCrdRRtGFB3QN1VMr85S2dSq6Ay2U/pub
created: '2026-12-16'
description: Hippo Scribe (gethipposcribe.com) is a Y Combinator-backed AI-assisted clinical documentation tool that records patient visits and generates notes instantly, aimed at physical therapists, occupational therapists, speech language pathologists, mobile/home health and pelvic health clinicians. It works alongside any web-based EMR (with a browser extension and integrations such as Jane), states it is HIPAA compliant with encryption in transit and at rest and signed BAAs, and offers a free trial. No public developer API is published.
image: https://framerusercontent.com/assets/K8IKo0uI4yRQKWYI3a0I51LLehA.png
layout: provider
modified: '2026-12-16'
name: Hippo Scribe
nav: Providers
network: true
overview: 'Hippo Scribe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Clinical Documentation, and Medical Scribe.


  Hippo Scribe''s developer surface includes documentation, engineering blog, signup flow, pricing, and 8 more developer resources.'
plans:
- name: Hippo Scribe Plans Pricing
  plan_count: 3
  slug: hippo-scribe-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Hippo Scribe Rate Limits
  slug: hippo-scribe-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 12.1
      score: 7.7
      weight: 0.15
    base: 19.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hippo Scribe Domain Security
  slug: hippo-scribe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hippo-scribe
tags:
- Company
- Healthcare
- Artificial Intelligence
- Clinical Documentation
- Medical Scribe
- Physical Therapy
- HIPAA
website: https://gethipposcribe.com
---
