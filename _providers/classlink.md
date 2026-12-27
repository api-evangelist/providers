---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: OneRoster v1.1-compliant REST API for exchanging K-12 roster data—users, orgs, courses, classes, enrollments, academicSessions, demographics, and resources—between ClassLink Roster Server and third-pa
  name: ClassLink OneRoster API
  slug: classlink-oneroster-api
- description: OAuth 2.0 authorization code flow enabling third-party applications to authenticate users via ClassLink LaunchPad, obtain access tokens, and retrieve identity profile data including name, email, and d
  name: ClassLink OAuth2 / SSO API
  slug: classlink-oauth2-sso-api
- description: API providing district-level edtech usage analytics, application engagement metrics, and license utilization data gathered by ClassLink Analytics and Analytics+, enabling administrators and vendors to
  name: ClassLink Analytics API
  slug: classlink-analytics-api
- description: REST API for provisioning and managing application accounts within ClassLink, allowing administrators to automate creation, update, and deprovisioning of user accounts in connected applications throug
  name: ClassLink Application Provisioning API
  slug: classlink-application-provisioning-api
artifact_total: 10
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/classlinkinc/request-libraries/issues
- group: auth
  href: https://artifacts.apis.io/classlink/security/classlink-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/classlink-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/classlink/security/classlink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/classlink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.classlink.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.classlink.com/s/classlink-partners-home
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/classlinkinc
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/classlinkinc/request-libraries
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/classlink
- group: other
  title: ''
  type: X
  url: https://twitter.com/classlink
- group: company
  title: ''
  type: Blog
  url: https://www.classlink.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.classlink.com/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.classlink.com/
- group: commercial
  href: https://artifacts.apis.io/classlink/plans/classlink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/classlink-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/classlink/rate-limits/classlink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/classlink-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/classlink/finops/classlink-finops.yml
  title: ''
  type: FinOps
  url: finops/classlink-finops.yml
- group: company
  href: https://artifacts.apis.io/classlink/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/classlink/json-ld/classlink-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/classlink-context.jsonld
- group: other
  href: https://artifacts.apis.io/classlink/compliance/classlink-compliance.yml
  title: ''
  type: Attestations
  url: compliance/classlink-compliance.yml
created: '2026-06-13'
description: ClassLink is an EdTech identity and access management platform purpose-built for K-12 school districts, providing single sign-on (SSO) to over 6,000 digital learning resources through its LaunchPad portal. The platform offers a OneRoster-compliant REST API for secure rostering and student data exchange, enabling automated provisioning and synchronization between student information systems and educational applications. ClassLink OneSync handles identity management and account provisioning integrations with any SIS, while Roster Server facilitates standards-based data sharing using OAuth 1.0 and OAuth 2.0. The Analytics and Analytics+ products expose usage telemetry APIs that help district administrators track edtech engagement and license utilization across all devices. ClassLink maintains open developer resources including multi-language request libraries (C#, Java, JavaScript, PHP, Ruby, Python, Go) on GitHub and a partner developer portal.
finops:
- has_sources: false
  method: generated
  name: ClassLink Finops
  primary_unit: ''
  service_category: ''
  slug: classlink-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/classlink.png
jsonld:
- class_count: 77
  name: Classlink Context
  property_count: 8
  slug: classlink-context
layout: provider
modified: '2026-06-13'
name: ClassLink
nav: Providers
network: true
overview: 'ClassLink is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including OneRoster API, and 3 more. Tagged areas include EdTech, Education, Identity, SSO, and OneRoster.


  The ClassLink catalog on APIs.io includes 1 JSON-LD context.


  ClassLink''s developer surface includes documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: ClassLink Plans Pricing
  plan_count: 3
  slug: classlink-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: ClassLink Rate Limits
  slug: classlink-rate-limits
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 18.4
      score: 13.7
      weight: 0.15
    base: 27.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.29
  coverage:
    artifact_dirs: 11
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 11.6
    discoverability: 78.6
    operational_transparency: 23.8
  previous_composite: 26.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/classlink/classlink-2026-06-20T174447.png
security:
- kind: domain-security
  name: ClassLink Domain Security
  slug: classlink-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: ClassLink Trust Center
  slug: classlink-trust-center
  summary_line: SOC 2, ISO 27001, CSA STAR
slug: classlink
tags:
- EdTech
- Education
- Identity
- SSO
- OneRoster
- Rostering
- Provisioning
- Analytics
- K-12
- LTI
- OAuth
- Student Data
- Authentication
website: https://www.classlink.com/
---
