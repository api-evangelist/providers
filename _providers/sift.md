---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Sift Agentic Access
  operation_count: 20
  slug: sift-agentic-access
  summary_line: 20 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: Apply and retrieve decisions against users, orders, sessions, and content.
  name: Sift Decisions API
  slug: sift-decisions-api
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: Stream user activity to Sift's machine learning models.
  name: Sift Events API
  slug: sift-events-api
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: Legacy API for labeling users to train models.
  name: Sift Labels API
  slug: sift-labels-api
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: Manage sub-merchant profiles for payment service providers.
  name: Sift PSP Merchant Management API
  slug: sift-psp-merchant-management-api
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: Retrieve real-time Sift Scores per abuse type.
  name: Sift Score API
  slug: sift-score-api
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: One-time passcode (OTP) step-up verification.
  name: Sift Verification API
  slug: sift-verification-api
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: Retrieve the status and results of Sift Workflow runs.
  name: Sift Workflows API
  slug: sift-workflows-api
artifact_total: 23
collections:
- collection_type: open
  name: Sift Decisions API
  slug: open-sift-decisions-api
- collection_type: open
  name: Sift Decisions Events API
  slug: open-sift-events-api
- collection_type: open
  name: Sift Decisions Labels API
  slug: open-sift-labels-api
- collection_type: open
  name: Sift Decisions PSP Merchant Management API
  slug: open-sift-psp-merchant-management-api
- collection_type: open
  name: Sift Decisions Score API
  slug: open-sift-score-api
- collection_type: open
  name: Sift Decisions Verification API
  slug: open-sift-verification-api
- collection_type: open
  name: Sift Decisions Workflows API
  slug: open-sift-workflows-api
- collection_type: open
  name: Sift API
  slug: open-sift
common:
- group: agent
  href: https://artifacts.apis.io/sift/agentic-access/sift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sift-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sift/security/sift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sift-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sift/authentication/sift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sift-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SiftScience
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sift-science
- group: company
  title: ''
  type: Website
  url: https://sift.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sift.com/docs
- group: commercial
  href: https://artifacts.apis.io/sift/plans/sift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sift-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sift/rate-limits/sift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sift-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sift/finops/sift-finops.yml
  title: ''
  type: FinOps
  url: finops/sift-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://sift.com/blog
created: '2026-07-12'
description: Sift is a digital trust and safety platform that uses machine learning to detect and prevent online fraud and abuse - payment fraud, account takeover, account abuse, content abuse, and promotion abuse. Applications stream user events to the Sift Events API, retrieve real-time risk Sift Scores (0-100) per abuse type, and act on them through the Decisions API, automated Workflows, verification (OTP), and PSP merchant risk management. Sift exposes a documented public REST API over HTTPS at https://api.sift.com with API-key authentication.
finops:
- has_sources: true
  method: generated
  name: Sift Finops
  primary_unit: ''
  service_category: Security and Fraud Prevention
  slug: sift-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sift.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sift.com over HTTP.
  name: Sift MCP Server
  slug: sift
modified: '2026-07-12'
name: Sift
nav: Providers
network: true
overview: 'Sift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Decisions API, Events API, Labels API, and 4 more. Tagged areas include Fraud Prevention, Risk Management, Trust and Safety, Machine Learning, and Payment Fraud.


  The Sift catalog on APIs.io includes 1 Spectral governance ruleset.


  Sift''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Sift Plans Pricing
  plan_count: 3
  slug: sift-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Sift Rate Limits
  slug: sift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Sift API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: sift-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.18
      facet: regulatory
      mean: 19.5
      score: 5.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.6
    developer_ergonomics: 31.0
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sift/sift-2026-09-02T155412.png
security:
- kind: authentication
  name: Sift Authentication
  slug: sift-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sift Domain Security
  slug: sift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sift
tags:
- Fraud Prevention
- Risk Management
- Trust and Safety
- Machine Learning
- Payment Fraud
- Account Takeover
- Chargebacks
- Digital Trust
website: https://sift.com
---
