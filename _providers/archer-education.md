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
- group: agent
  href: https://artifacts.apis.io/archer-education/llms/archer-education-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archer-education-llms.txt
- group: other
  href: https://artifacts.apis.io/archer-education/hosts/archer-education-hosts.yml
  title: ''
  type: Hosts
  url: hosts/archer-education-hosts.yml
- group: build
  href: https://artifacts.apis.io/archer-education/integrations/archer-education-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/archer-education-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/archer-education/vendors/archer-education-vendors.yml
  title: ''
  type: Vendors
  url: vendors/archer-education-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.archeredu.com/resources/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.archeredu.com/resources/workshops/watch-cc-onboarding/
- group: auth
  href: https://artifacts.apis.io/archer-education/security/archer-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archer-education-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.archeredu.com
- group: company
  title: ''
  type: About
  url: https://www.archeredu.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://www.archeredu.com/contact/
- group: company
  title: ''
  type: Newsroom
  url: https://www.archeredu.com/news/
- group: other
  title: ''
  type: Resources
  url: https://www.archeredu.com/resources/
- group: company
  title: ''
  type: Careers
  url: https://www.archeredu.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/archereducation
- group: other
  title: ''
  type: RSSFeed
  url: https://www.archeredu.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.archeredu.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.archeredu.com/terms-of-use/
created: '2026-12-09'
description: Archer Education (ArcherEDU, archeredu.com) is a higher education technology and marketing partner that helps colleges and universities grow online program enrollments. Its Online Growth Enablement (OGE) model combines performance and enrollment marketing, AI-ready organic strategy, admissions and retention support, market potential analysis, strategy development, and business intelligence and insights. Backed by Bonfire Ventures. The company publishes no public developer API; its site is a WordPress marketing site.
image: https://www.archeredu.com/wp-content/uploads/2025/01/ArcherLogoTagEPS-1.png
layout: provider
modified: '2026-12-09'
name: Archer Education
nav: Providers
network: true
overview: 'Archer Education is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Higher Education, EdTech, Enrollment Marketing, and Digital Marketing.


  Archer Education''s developer surface includes documentation, getting-started guide, and 15 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 18.4
      score: 10.2
      weight: 0.15
    base: 13.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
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
    regime: Education & Research
    regime_id: education
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Archer Education Domain Security
  slug: archer-education-domain-security
  summary_line: TLSv1.3 · DMARC
slug: archer-education
tags:
- Company
- Higher Education
- EdTech
- Enrollment Marketing
- Digital Marketing
- E-Learning
- Student Retention
website: https://www.archeredu.com
---
