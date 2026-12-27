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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/amitree/plans/amitree-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amitree-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/amitree/llms/amitree-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amitree-llms.txt
- group: auth
  href: https://artifacts.apis.io/amitree/well-known/amitree-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amitree-support-security.txt
- group: agent
  href: https://artifacts.apis.io/amitree/well-known/amitree-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amitree-well-known.yml
- group: other
  href: https://artifacts.apis.io/amitree/hosts/amitree-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amitree-hosts.yml
- group: build
  href: https://artifacts.apis.io/amitree/integrations/amitree-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amitree-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amitree/vendors/amitree-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amitree-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.amitree.com/resources/press/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.insiderealestate.com/en/articles/8723046-getting-started-with-boldtrail-recruit
- group: docs
  title: ''
  type: Documentation
  url: https://developer.insiderealestate.com/
- group: auth
  href: https://artifacts.apis.io/amitree/security/amitree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amitree-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amitree.com/
- group: company
  title: ''
  type: About
  url: https://www.amitree.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amitree.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://www.amitree.com/try-folio/
- group: start
  title: ''
  type: Login
  url: https://www.amitree.com/users/sign_in
- group: operate
  title: ''
  type: Support
  url: https://support.amitree.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.amitree.com/resources/category/blog/
- group: auth
  title: ''
  type: Security
  url: https://www.amitree.com/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amitree.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insiderealestate.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amitree/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/amitreeinc
created: '2026-12-09'
description: Amitree is the company behind Folio by Amitree, an AI-powered email assistant that lives inside Gmail / Google Workspace and Outlook / Office 365 and automatically organizes a real estate professional's email, attachments, contacts and key dates into Smart Folders by client and transaction. Folio adds transaction timelines, calendar sync, DocuSign and Google Drive integrations, shared team access and compliance export. The site footer lists Inside RE, LLC (Inside Real Estate) as the copyright holder. Backed by Accel.
image: https://www.amitree.com/wp-content/uploads/2019/12/cropped-Amitree_Symbol_Color-192x192.png
layout: provider
modified: '2026-12-09'
name: Amitree
nav: Providers
network: true
overview: 'Amitree is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Email, Productivity, and Artificial Intelligence.


  Amitree''s developer surface includes getting-started guide, documentation, pricing, signup flow, support, engineering blog, and 17 more developer resources.'
plans:
- name: Amitree Plans Pricing
  plan_count: 3
  slug: amitree-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Amitree Rate Limits
  slug: amitree-rate-limits
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 25.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.69
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Amitree Domain Security
  slug: amitree-domain-security
  summary_line: TLSv1.2 · DMARC
slug: amitree
tags:
- Company
- Real Estate
- Email
- Productivity
- Artificial Intelligence
- Transaction Management
- Gmail
- Outlook
website: https://www.amitree.com/
---
