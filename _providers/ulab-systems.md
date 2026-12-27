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
- group: build
  href: https://artifacts.apis.io/ulab-systems/integrations/ulab-systems-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ulab-systems-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/ulab-systems/llms/ulab-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ulab-systems-llms.txt
- group: other
  href: https://artifacts.apis.io/ulab-systems/hosts/ulab-systems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ulab-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/ulab-systems/vendors/ulab-systems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ulab-systems-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uLabSystems
- group: auth
  href: https://artifacts.apis.io/ulab-systems/security/ulab-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ulab-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ulabsystems.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ulabsystems.com/news-events/blog-posts/
- group: operate
  title: ''
  type: Support
  url: https://www.ulabsystems.com/request-a-demo/
- group: start
  title: ''
  type: Login
  url: https://udesign.cloud/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ulabsystems.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ulabsystems.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://www.ulabsystems.com/careers/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SystemsUlab
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ulabsystems
- group: other
  title: ''
  type: X-SecondaryMarketListing
  url: https://www.nasdaqprivatemarket.com/
created: '2026-12-24'
description: uLab Systems, Inc. is a digital orthodontics company whose team helped develop the original clear aligner technology. It provides orthodontic practices with uDesign, AI-assisted aligner treatment planning software (including the cloud-based uDesign Cloud), uAssist concierge treatment planning, uSmile aligners and retainers, indirect bonding, in-office printing and custom packaging. It is listed on the Nasdaq Private Market secondary venue.
image: https://www.ulabsystems.com/wp-content/uploads/2025/02/uDesign-Cloud-Close-up.png
layout: provider
modified: '2026-12-24'
name: uLab Systems
nav: Providers
network: true
overview: 'uLab Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Orthodontics, Clear Aligners, Dental Technology, and Healthcare.


  uLab Systems'' developer surface includes engineering blog, support, and 14 more developer resources.'
plans:
- name: uLab Systems Plans Pricing
  plan_count: 0
  slug: ulab-systems-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: uLab Systems Rate Limits
  slug: ulab-systems-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: uLab Systems Domain Security
  slug: ulab-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ulab-systems
tags:
- Company
- Orthodontics
- Clear Aligners
- Dental Technology
- Healthcare
- Treatment Planning Software
- Digital Health
website: https://www.ulabsystems.com/
---
