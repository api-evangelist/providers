---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 12
asyncapis:
- description: ''
  name: Firstup Webhooks
  slug: firstup-webhooks
common:
- group: other
  href: https://artifacts.apis.io/firstup/hosts/firstup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firstup-hosts.yml
- group: other
  href: https://artifacts.apis.io/firstup/vendors/firstup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firstup-vendors.yml
- group: auth
  href: https://artifacts.apis.io/firstup/security/firstup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-02'
  detail: Provider's documentation site firstup.io returns JavaScript-heavy pages with no machine-readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://firstup.io
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Firstup provides a modern employee communications platform that helps organizations deliver timely, personalized messages to their workforce across multiple channels. The solution enables HR, internal communications, and leadership teams to create, schedule, and track announcements, alerts, and engagement campaigns. Features include targeted audience segmentation, analytics dashboards, mobile app integration, and compliance with corporate policies. Firstup aims to improve employee engagement, streamline information flow, and ensure critical updates reach the right people at the right time.
json_schemas:
- name: PostV2FeedPostsContentidCommentsCommentidPostnumberRepliesRe
  property_count: 2
  slug: firstup-post-v2-feed-posts-contentid-comments-commentid-postnumber-replies-re
- name: PostV2FeedPostsContentidCommentsRequest
  property_count: 3
  slug: firstup-post-v2-feed-posts-contentid-comments-request
- name: PutV2FeedPostsContentidCommentsCommentidReportRequest
  property_count: 1
  slug: firstup-put-v2-feed-posts-contentid-comments-commentid-report-request
- name: PutV2FeedPostsContentidCommentsCommentidRequest
  property_count: 1
  slug: firstup-put-v2-feed-posts-contentid-comments-commentid-request
- name: PutV2FeedPostsContentidReportRequest
  property_count: 1
  slug: firstup-put-v2-feed-posts-contentid-report-request
jsonld:
- class_count: 5
  name: Firstup Context
  property_count: 4
  slug: firstup-context
layout: provider
modified: '2026-12-02'
name: Firstup
nav: Providers
network: true
overview: 'Firstup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Communications, Human Resources, Internal Communications, and Engagement.


  The Firstup catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Firstup API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: firstup-rules
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 18.8
      score: 13.5
      weight: 0.15
    base: 17.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.0
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 32.5
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 17.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Firstup Authentication
  slug: firstup-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Firstup Domain Security
  slug: firstup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Firstup Vulnerability Disclosure
  slug: firstup-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Firstup Trust Center
  slug: firstup-trust-center
  summary_line: SOC 2, ISO 27001
slug: firstup
tags:
- Company
- Employee Communications
- Human Resources
- Internal Communications
- Engagement
- Software-as-a-Service
website: https://www.nasdaqprivatemarket.com/
---
