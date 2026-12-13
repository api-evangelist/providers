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
    agent_skills: verified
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: The Wagtail REST API v2 exposes site content — pages, images, documents, and redirects — as JSON. Endpoints support filtering by field value, tree relationships (child_of, ancestor_of, descendant_of),
  name: Wagtail API v2
  slug: wagtail-api-v2
- description: 'Wagtail API v3, a preview introduced in Wagtail 8.0 and built on Django Ninja, adds authenticated CMS writes to content reads: create and update pages, images, documents and snippets, save draft revis'
  name: Wagtail API v3
  slug: wagtail-api-v3
artifact_total: 7
common:
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/wagtail/agent-skills/tree/main/skills/wagtail-api
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/wagtail/agent-skills/tree/main/skills/wagtail-backend
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/wagtail/agent-skills/tree/main/skills/wagtail-content-modeling
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/wagtail/agent-skills/tree/main/skills/wagtail-frontend
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/wagtail/agent-skills/tree/main/skills/wagtail-upgrade
- group: auth
  href: https://artifacts.apis.io/wagtail/security/wagtail-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wagtail-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wagtail/security/wagtail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wagtail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wagtail.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wagtail.org/en/latest/advanced_topics/api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/wagtail
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wagtail-cms
- group: company
  title: ''
  type: Blog
  url: https://wagtail.org/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://wagtail.org/services/
- group: other
  title: ''
  type: X
  url: https://twitter.com/WagtailCMS
- group: commercial
  href: https://artifacts.apis.io/wagtail/plans/wagtail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wagtail-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wagtail/rate-limits/wagtail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wagtail-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wagtail/finops/wagtail-finops.yml
  title: ''
  type: FinOps
  url: finops/wagtail-finops.yml
- group: company
  href: https://artifacts.apis.io/wagtail/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/wagtail/json-ld/wagtail.json
  title: ''
  type: JSONLD
  url: json-ld/wagtail.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/wagtail/wip-maintainer-skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/wagtail/wip-maintainer-workflows
created: 2026-06-13
description: Wagtail is a leading open-source Python content management system built on Django. It provides a REST API v2 for accessing pages, images, documents, snippets, and custom content types in both headless and traditional deployments. The API delivers JSON-formatted content to web, mobile, and other non-web clients, supporting filtering, full-text search, field selection, and pagination. Wagtail is used by NASA, Google, NHS, Mozilla, MIT, and thousands of other organisations worldwide.
finops:
- has_sources: false
  method: generated
  name: Wagtail Finops
  primary_unit: ''
  service_category: ''
  slug: wagtail-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wagtail.png
layout: provider
modified: '2026-06-13'
name: Wagtail
nav: Providers
network: true
overview: 'Wagtail is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CMS, Content Management, Django, Python, and Headless CMS.


  Wagtail''s developer surface includes documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Wagtail Plans Pricing
  plan_count: 5
  slug: wagtail-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Wagtail Rate Limits
  slug: wagtail-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 15.1
      score: 11.8
      weight: 0.15
    base: 15.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wagtail/wagtail-2026-06-20T201200.png
security:
- kind: domain-security
  name: Wagtail Domain Security
  slug: wagtail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wagtail Vulnerability Disclosure
  slug: wagtail-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wagtail
tags:
- CMS
- Content Management
- Django
- Python
- Headless CMS
- Open Source
- REST API
- Pages
- Image
- Documents
website: https://wagtail.org
---
