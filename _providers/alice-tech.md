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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/alice-tech/security/alice-tech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alice-tech-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/alice-tech/security/alice-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alice-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alice-tech/security/alice-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alice-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alicetechnologies.com
- group: other
  title: ''
  type: Product
  url: https://www.alicetechnologies.com/construction-project-scheduling-software
- group: other
  title: ''
  type: ALICEOptimize
  url: https://www.alicetechnologies.com/alice-optimize
- group: commercial
  title: ''
  type: ALICEPlan
  url: https://www.alicetechnologies.com/alice-plan
- group: other
  title: ''
  type: ALICEModel
  url: https://www.alicetechnologies.com/alice-model
- group: other
  title: ''
  type: InsightsAgent
  url: https://www.alicetechnologies.com/construction-schedule-insights-agent
- group: other
  title: ''
  type: Solutions
  url: https://www.alicetechnologies.com/solutions
- group: other
  title: ''
  type: Company
  url: https://www.alicetechnologies.com/about
- group: start
  title: ''
  type: Demo
  url: https://www.alicetechnologies.com/alice-demo
- group: company
  title: ''
  type: Careers
  url: https://www.alicetechnologies.com/careers-2
- group: operate
  title: ''
  type: Support
  url: https://support.alicetechnologies.com
- group: company
  title: ''
  type: Blog
  url: https://blog.alicetechnologies.com
- group: other
  title: ''
  type: CaseStudies
  url: https://blog.alicetechnologies.com/case-studies
- group: company
  title: ''
  type: News
  url: https://blog.alicetechnologies.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alicetechnologies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alice-technologies
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@alicetechnologies
created: '2026-05-25'
description: ALICE Technologies is a Menlo Park, California construction technology company that builds an AI-driven generative scheduling and construction optioneering platform. The product simulates millions of possible construction sequences for a project — varying crews, equipment, methods, and constraints — to find optimal schedules, accelerate timelines, recover delayed projects, and de-risk capital project delivery. ALICE's suite includes ALICE Optimize (generative scheduling from imported Primavera P6 or Microsoft Project schedules), ALICE Plan (a 2D visual planning canvas overlaid on drawings), ALICE Model (BIM-driven schedule generation from 3D models), and the Schedule Insights Agent (an LLM-powered conversational interface for analysing and recommending schedule changes, including automated DCMA 14-point schedule quality scoring). The platform is sold as SaaS to general contractors, owners and developers, and consultants working on industrial (data centres, energy, semiconductors),
  infrastructure (rail, highway, tunnels), and commercial projects, with reported impacts including up to 17% reduction in project duration and 14% labor cost savings. ALICE was founded in 2015 by René Morkos (Stanford PhD) and is backed by Merus Capital, Foundamental, Future Ventures, Lightspeed, Blackhorn Ventures, and Brick and Mortar; in 2026 it announced a formal alliance with McKinsey to deploy generative scheduling on capital projects. ALICE integrates by importing from Primavera P6, Primavera Cloud, Microsoft Project, and BIM/drawing formats, but does not publish a public developer API, SDK, or open-source repository — integration is delivered via the product's import/export surface and customer-success engagements.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alice-tech.png
layout: provider
modified: '2026-05-25'
name: ALICE Technologies
nav: Providers
network: true
overview: 'ALICE Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Construction Technology, Scheduling, Generative Scheduling, and Construction Optioneering.


  ALICE Technologies'' developer surface includes support, engineering blog, product news, YouTube channel, and 16 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alice-tech/alice-tech-2026-06-20T171521.png
security:
- kind: domain-security
  name: ALICE Technologies Domain Security
  slug: alice-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ALICE Technologies Vulnerability Disclosure
  slug: alice-tech-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ALICE Technologies Trust Center
  slug: alice-tech-trust-center
  summary_line: SOC 2
slug: alice-tech
tags:
- Construction
- Construction Technology
- Scheduling
- Generative Scheduling
- Construction Optioneering
- Project Planning
- BIM
- Primavera P6
- Microsoft Project
- Schedule Optimization
- DCMA 14-Point
- Artificial Intelligence
- LLM
- Capital Projects
- Infrastructure
- Industrial Construction
website: https://www.alicetechnologies.com
---
